import httpx

from pipedrive_client.base_schema import Logger
from pipedrive_client.deal.schemas import Deal, NewDeal
from pipedrive_client.decorators import apiendpoint


class PipedriveDealClient:
    def __init__(
        self, httpx_client: httpx.Client, logger: Logger, *args, **kwargs
    ) -> None:
        self._httpx_client: httpx.Client = httpx_client
        self._logger: Logger = logger

    @apiendpoint(url="/api/v2/deals", method="GET")
    def get_all_deals(self, request: httpx.Request, /) -> tuple[Deal, ...]:
        self._logger.info("Retrieving all deals")
        response = self._httpx_client.send(request)
        response.raise_for_status()

        response_json = response.json()
        deals = tuple(Deal(**deal) for deal in response_json["data"])
        self._logger.info(f"Retrieved {len(deals)} deals")
        return deals

    @apiendpoint(url="/api/v2/deals/{id}", method="GET")
    def get_deal(self, request: httpx.Request, /, id: int) -> Deal:
        self._logger.info(f"Retrieving deal with ID: {id}")
        response = self._httpx_client.send(request)
        response.raise_for_status()

        response_json = response.json()
        deal = Deal(**response_json["data"])
        self._logger.info(f"Retrieved deal with ID: {deal.id}")
        return deal

    @apiendpoint(url="/api/v2/deals", method="POST")
    def create_deal(self, request: httpx.Request, /, deal_data: NewDeal) -> Deal:
        self._logger.info(f"Creating a new deal with title: {deal_data.title}")
        request = self._httpx_client.build_request(
            request.method, request.url, json=deal_data.serialize_wo_none()
        )
        response = self._httpx_client.send(request)
        response.raise_for_status()

        response_json = response.json()
        deal = Deal(**response_json["data"])
        self._logger.info(f"Deal created successfully. Deal has ID: {deal.id}")
        return deal
