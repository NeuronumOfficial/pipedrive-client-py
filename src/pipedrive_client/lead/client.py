import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.lead import responses as r
from pipedrive_client.lead import schemas as s


class PipedriveLeadClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/leads", method="GET")
    def get_leads(
        self, request: httpx.Request, /, *, query: s.GetLeadsQuery | None = None
    ) -> r.GetLeadsResponse:
        return self._send(request, r.GetLeadsResponse, query=query)

    @apiendpoint(url="/api/v1/leads", method="POST")
    def add_lead(self, request: httpx.Request, /, data: s.AddLeadRequest) -> r.AddLeadResponse:
        return self._send(request, r.AddLeadResponse, body=data)

    @apiendpoint(url="/api/v1/leads/archived", method="GET")
    def get_archived_leads(
        self, request: httpx.Request, /, *, query: s.GetArchivedLeadsQuery | None = None
    ) -> r.GetArchivedLeadsResponse:
        return self._send(request, r.GetArchivedLeadsResponse, query=query)

    @apiendpoint(url="/api/v1/leads/{id}", method="GET")
    def get_lead(self, request: httpx.Request, /, id: str) -> r.GetLeadResponse:
        return self._send(request, r.GetLeadResponse)

    @apiendpoint(url="/api/v1/leads/{id}", method="PATCH")
    def update_lead(
        self, request: httpx.Request, /, id: str, data: s.UpdateLeadRequest | None = None
    ) -> r.UpdateLeadResponse:
        return self._send(request, r.UpdateLeadResponse, body=data)

    @apiendpoint(url="/api/v1/leads/{id}", method="DELETE")
    def delete_lead(self, request: httpx.Request, /, id: str) -> r.DeleteLeadResponse:
        return self._send(request, r.DeleteLeadResponse)

    @apiendpoint(url="/api/v1/leads/{id}/permittedUsers", method="GET")
    def get_lead_users(self, request: httpx.Request, /, id: str) -> r.GetLeadUsersResponse:
        return self._send(request, r.GetLeadUsersResponse)

    @apiendpoint(url="/api/v2/leads/search", method="GET")
    def search_leads(
        self, request: httpx.Request, /, query: s.SearchLeadsQuery
    ) -> r.SearchLeadsResponse:
        return self._send(request, r.SearchLeadsResponse, query=query)

    @apiendpoint(url="/api/v2/leads/{id}/convert/deal", method="POST")
    def convert_lead_to_deal(
        self, request: httpx.Request, /, id: str, data: s.ConvertLeadToDealRequest | None = None
    ) -> r.ConvertLeadToDealResponse:
        return self._send(request, r.ConvertLeadToDealResponse, body=data)

    @apiendpoint(url="/api/v2/leads/{id}/convert/status/{conversion_id}", method="GET")
    def get_lead_conversion_status(
        self, request: httpx.Request, /, id: str, conversion_id: str
    ) -> r.GetLeadConversionStatusResponse:
        return self._send(request, r.GetLeadConversionStatusResponse)
