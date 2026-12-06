import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.lead_source import responses as r


class PipedriveLeadSourceClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/leadSources", method="GET")
    def get_lead_sources(self, request: httpx.Request, /) -> r.GetLeadSourcesResponse:
        return self._send(request, r.GetLeadSourcesResponse)
