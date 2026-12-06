import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.lead_field import responses as r
from pipedrive_client.lead_field import schemas as s


class PipedriveLeadFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/leadFields", method="GET")
    def get_lead_fields(
        self, request: httpx.Request, /, *, query: s.GetLeadFieldsQuery | None = None
    ) -> r.GetLeadFieldsResponse:
        return self._send(request, r.GetLeadFieldsResponse, query=query)
