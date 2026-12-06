import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.currency import responses as r
from pipedrive_client.currency import schemas as s


class PipedriveCurrencyClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/currencies", method="GET")
    def get_currencies(
        self, request: httpx.Request, /, *, query: s.GetCurrenciesQuery | None = None
    ) -> r.GetCurrenciesResponse:
        return self._send(request, r.GetCurrenciesResponse, query=query)
