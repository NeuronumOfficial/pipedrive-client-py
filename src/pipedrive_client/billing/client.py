import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.billing import responses as r
from pipedrive_client.decorators import apiendpoint


class PipedriveBillingClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/billing/subscriptions/addons", method="GET")
    def get_company_addons(self, request: httpx.Request, /) -> r.GetCompanyAddonsResponse:
        return self._send(request, r.GetCompanyAddonsResponse)
