import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.item_search import responses as r
from pipedrive_client.item_search import schemas as s


class PipedriveItemSearchClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/itemSearch", method="GET")
    def search_item(
        self, request: httpx.Request, /, query: s.SearchItemQuery
    ) -> r.SearchItemResponse:
        return self._send(request, r.SearchItemResponse, query=query)

    @apiendpoint(url="/api/v2/itemSearch/field", method="GET")
    def search_item_by_field(
        self, request: httpx.Request, /, query: s.SearchItemByFieldQuery
    ) -> r.SearchItemByFieldResponse:
        return self._send(request, r.SearchItemByFieldResponse, query=query)
