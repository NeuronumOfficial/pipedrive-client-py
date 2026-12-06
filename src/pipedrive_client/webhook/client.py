import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.webhook import responses as r
from pipedrive_client.webhook import schemas as s


class PipedriveWebhookClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/webhooks", method="GET")
    def get_webhooks(self, request: httpx.Request, /) -> r.GetWebhooksResponse:
        return self._send(request, r.GetWebhooksResponse)

    @apiendpoint(url="/api/v1/webhooks", method="POST")
    def add_webhook(
        self, request: httpx.Request, /, data: s.AddWebhookRequest
    ) -> r.AddWebhookResponse:
        return self._send(request, r.AddWebhookResponse, body=data)

    @apiendpoint(url="/api/v1/webhooks/{id}", method="DELETE")
    def delete_webhook(self, request: httpx.Request, /, id: int) -> r.DeleteWebhookResponse:
        return self._send(request, r.DeleteWebhookResponse)
