import inspect
import json
import logging
import unittest
from unittest.mock import patch

import httpx

from pipedrive_client import Deal, NewDeal, PipedriveClient
from pipedrive_client.deal.client import PipedriveDealClient


class PipedriveClientTests(unittest.TestCase):
    def test_httpx_client_is_created_only_when_entering_context(self):
        with patch("pipedrive_client.rest_api.httpx.Client") as httpx_client:
            client = PipedriveClient("https://example.test/proxy/", "test-token")
            httpx_client.assert_not_called()

            with self.assertRaisesRegex(RuntimeError, "with block"):
                client.deal

            with client as entered_client:
                self.assertIs(entered_client, client)
                self.assertIsInstance(client.deal, PipedriveDealClient)
                httpx_client.assert_called_once_with(
                    base_url="https://example.test/proxy",
                    headers={"X-API-TOKEN": "test-token"},
                )

            httpx_client.return_value.close.assert_called_once_with()
            with self.assertRaisesRegex(RuntimeError, "with block"):
                client.deal

    def test_nested_contexts_are_rejected_without_leaking_client(self):
        with patch("pipedrive_client.rest_api.httpx.Client") as httpx_client:
            with PipedriveClient("https://example.test", "test-token") as client:
                with self.assertRaisesRegex(RuntimeError, "already"):
                    with client:
                        self.fail("Nested client context should not be entered")
                httpx_client.assert_called_once()

            httpx_client.return_value.close.assert_called_once_with()

    def test_context_can_be_reused_after_exit(self):
        httpx_clients = [httpx.Client(), httpx.Client()]
        for httpx_client in httpx_clients:
            self.addCleanup(httpx_client.close)

        with patch(
            "pipedrive_client.rest_api.httpx.Client", side_effect=httpx_clients
        ):
            client = PipedriveClient("https://example.test", "test-token")
            with client:
                first_deal_client = client.deal
            self.assertTrue(httpx_clients[0].is_closed)

            with client:
                self.assertIsNot(client.deal, first_deal_client)
                self.assertFalse(httpx_clients[1].is_closed)
            self.assertTrue(httpx_clients[1].is_closed)

    def test_context_manager_returns_client_and_closes_it(self):
        httpx_client = httpx.Client(
            base_url="https://example.test",
            transport=httpx.MockTransport(
                lambda _request: httpx.Response(200, json={"data": []})
            ),
        )
        self.addCleanup(httpx_client.close)
        with patch("pipedrive_client.rest_api.httpx.Client", return_value=httpx_client):
            client = PipedriveClient("https://example.test", "test-token")
            with client as entered_client:
                self.assertIs(entered_client, client)
                self.assertFalse(httpx_client.is_closed)
                self.assertEqual(entered_client.deal.get_all_deals(), ())

        self.assertTrue(httpx_client.is_closed)

    def test_context_manager_closes_client_when_block_raises(self):
        httpx_client = httpx.Client()
        self.addCleanup(httpx_client.close)
        with patch("pipedrive_client.rest_api.httpx.Client", return_value=httpx_client):
            client = PipedriveClient("https://example.test", "test-token")
            with self.assertRaisesRegex(ValueError, "example error"):
                with client:
                    raise ValueError("example error")

        self.assertTrue(httpx_client.is_closed)

    def test_public_deal_signatures(self):
        with httpx.Client() as httpx_client:
            client = PipedriveDealClient(httpx_client, logging.getLogger(__name__))
            for method, parameters in (
                (client.get_all_deals, []),
                (client.get_deal, ["id"]),
                (client.create_deal, ["deal_data"]),
            ):
                with self.subTest(method=method.__name__):
                    self.assertEqual(
                        list(inspect.signature(method).parameters), parameters
                    )

    def test_get_deal_accepts_positional_and_keyword_id(self):
        requests = []

        def respond(request):
            requests.append(request)
            return httpx.Response(200, json={"data": {"id": 42, "title": "Example"}})

        with httpx.Client(
            base_url="https://example.test/proxy/",
            headers={"X-API-TOKEN": "test-token"},
            transport=httpx.MockTransport(respond),
        ) as httpx_client:
            client = PipedriveDealClient(httpx_client, logging.getLogger(__name__))
            self.assertEqual(client.get_deal(42).id, 42)
            self.assertEqual(client.get_deal(id=42).id, 42)

        self.assertEqual(len(requests), 2)
        for request in requests:
            self.assertEqual(request.method, "GET")
            self.assertEqual(
                str(request.url), "https://example.test/proxy/api/v2/deals/42"
            )
            self.assertEqual(request.headers["X-API-TOKEN"], "test-token")

    def test_decorated_endpoint_rejects_invalid_arguments_before_building_request(self):
        with httpx.Client() as httpx_client:
            client = PipedriveDealClient(httpx_client, logging.getLogger(__name__))
            with patch.object(httpx_client, "build_request") as build_request:
                for args, kwargs in (
                    ((), {}),
                    ((42, 43), {}),
                    ((42,), {"id": 43}),
                    ((), {"id": 42, "request": None}),
                ):
                    with self.subTest(args=args, kwargs=kwargs):
                        with self.assertRaises(TypeError):
                            client.get_deal(*args, **kwargs)
                build_request.assert_not_called()

    def test_endpoint_uses_client_base_url_and_headers(self):
        for base_url in (
            "https://example.test",
            "https://example.test/",
            "https://example.test/proxy/",
        ):
            with self.subTest(base_url=base_url):
                requests = []

                def respond(request):
                    requests.append(request)
                    return httpx.Response(200, json={"data": []})

                httpx_client = httpx.Client
                with patch(
                    "pipedrive_client.rest_api.httpx.Client",
                    side_effect=lambda **kwargs: httpx_client(
                        transport=httpx.MockTransport(respond), **kwargs
                    ),
                ):
                    with PipedriveClient(base_url, "test-token") as client:
                        self.assertEqual(client.deal.get_all_deals(), ())
                self.assertEqual(
                    str(requests[0].url), base_url.rstrip("/") + "/api/v2/deals"
                )
                self.assertEqual(requests[0].headers["X-API-TOKEN"], "test-token")

    def test_create_and_list_deals(self):
        requests = []

        def respond(request):
            requests.append(request)
            data = {"id": 42, "title": "Example", "value": 0.0}
            return httpx.Response(200, json={"data": data if request.method == "POST" else [data]})

        transport = httpx.MockTransport(respond)
        httpx_client = httpx.Client
        with patch(
            "pipedrive_client.rest_api.httpx.Client",
            side_effect=lambda **kwargs: httpx_client(transport=transport, **kwargs),
        ):
            with PipedriveClient("https://example.test/", "test-token") as client:
                created = client.deal.create_deal(NewDeal(title="Example", value=0.0))
                self.assertIsInstance(created, Deal)
                self.assertEqual(created.id, 42)
                self.assertEqual(client.deal.get_all_deals(), (created,))

        self.assertEqual([request.method for request in requests], ["POST", "GET"])
        self.assertEqual(str(requests[0].url), "https://example.test/api/v2/deals")
        self.assertEqual(requests[0].headers["X-API-TOKEN"], "test-token")
        self.assertEqual(json.loads(requests[0].content), {"title": "Example", "value": 0.0})
