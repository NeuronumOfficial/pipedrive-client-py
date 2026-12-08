import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.deal_field import responses as r
from pipedrive_client.deal_field import schemas as s
from pipedrive_client.decorators import apiendpoint


class PipedriveDealFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/dealFields", method="DELETE")
    def delete_deal_fields(
        self, request: httpx.Request, /, query: s.DeleteDealFieldsQuery
    ) -> r.DeleteDealFieldsResponse:
        return self._send(request, r.DeleteDealFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/dealFields", method="GET")
    def get_deal_fields(
        self, request: httpx.Request, /, *, query: s.GetDealFieldsQuery | None = None
    ) -> r.GetDealFieldsResponse:
        return self._send(request, r.GetDealFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/dealFields", method="POST")
    def add_deal_field(
        self, request: httpx.Request, /, data: s.AddDealFieldRequest
    ) -> r.AddDealFieldResponse:
        return self._send(request, r.AddDealFieldResponse, body=data)

    @apiendpoint(url="/api/v2/dealFields/{field_code}", method="GET")
    def get_deal_field(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        *,
        query: s.GetDealFieldQuery | None = None,
    ) -> r.GetDealFieldResponse:
        return self._send(request, r.GetDealFieldResponse, query=query)

    @apiendpoint(url="/api/v2/dealFields/{field_code}", method="PATCH")
    def update_deal_field(
        self, request: httpx.Request, /, field_code: str, data: s.UpdateDealFieldRequest
    ) -> r.UpdateDealFieldResponse:
        return self._send(request, r.UpdateDealFieldResponse, body=data)

    @apiendpoint(url="/api/v2/dealFields/{field_code}", method="DELETE")
    def delete_deal_field(
        self, request: httpx.Request, /, field_code: str
    ) -> r.DeleteDealFieldResponse:
        return self._send(request, r.DeleteDealFieldResponse)

    @apiendpoint(url="/api/v2/dealFields/{field_code}/options", method="POST")
    def add_deal_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.AddDealFieldRequestOptionsItem],
    ) -> r.AddDealFieldOptionsResponse:
        return self._send(request, r.AddDealFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/dealFields/{field_code}/options", method="DELETE")
    def delete_deal_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.DeleteDealFieldOptionsRequestItem],
    ) -> r.DeleteDealFieldOptionsResponse:
        return self._send(request, r.DeleteDealFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/dealFields/{field_code}/options", method="PATCH")
    def update_deal_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.UpdateDealFieldOptionsRequestItem],
    ) -> r.UpdateDealFieldOptionsResponse:
        return self._send(request, r.UpdateDealFieldOptionsResponse, body=data)
