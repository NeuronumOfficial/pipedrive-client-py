import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.organization_field import responses as r
from pipedrive_client.organization_field import schemas as s


class PipedriveOrganizationFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/organizationFields", method="DELETE")
    def delete_organization_fields(
        self, request: httpx.Request, /, query: s.DeleteOrganizationFieldsQuery
    ) -> r.DeleteOrganizationFieldsResponse:
        return self._send(request, r.DeleteOrganizationFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/organizationFields", method="GET")
    def get_organization_fields(
        self, request: httpx.Request, /, *, query: s.GetOrganizationFieldsQuery | None = None
    ) -> r.GetOrganizationFieldsResponse:
        return self._send(request, r.GetOrganizationFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/organizationFields", method="POST")
    def add_organization_field(
        self, request: httpx.Request, /, data: s.AddOrganizationFieldRequest
    ) -> r.AddOrganizationFieldResponse:
        return self._send(request, r.AddOrganizationFieldResponse, body=data)

    @apiendpoint(url="/api/v2/organizationFields/{field_code}", method="GET")
    def get_organization_field(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        *,
        query: s.GetOrganizationFieldQuery | None = None,
    ) -> r.GetOrganizationFieldResponse:
        return self._send(request, r.GetOrganizationFieldResponse, query=query)

    @apiendpoint(url="/api/v2/organizationFields/{field_code}", method="PATCH")
    def update_organization_field(
        self, request: httpx.Request, /, field_code: str, data: s.UpdateOrganizationFieldRequest
    ) -> r.UpdateOrganizationFieldResponse:
        return self._send(request, r.UpdateOrganizationFieldResponse, body=data)

    @apiendpoint(url="/api/v2/organizationFields/{field_code}", method="DELETE")
    def delete_organization_field(
        self, request: httpx.Request, /, field_code: str
    ) -> r.DeleteOrganizationFieldResponse:
        return self._send(request, r.DeleteOrganizationFieldResponse)

    @apiendpoint(url="/api/v2/organizationFields/{field_code}/options", method="POST")
    def add_organization_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.AddOrganizationFieldRequestOptionsItem],
    ) -> r.AddOrganizationFieldOptionsResponse:
        return self._send(request, r.AddOrganizationFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/organizationFields/{field_code}/options", method="DELETE")
    def delete_organization_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.DeleteOrganizationFieldOptionsRequestItem],
    ) -> r.DeleteOrganizationFieldOptionsResponse:
        return self._send(request, r.DeleteOrganizationFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/organizationFields/{field_code}/options", method="PATCH")
    def update_organization_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.UpdateOrganizationFieldOptionsRequestItem],
    ) -> r.UpdateOrganizationFieldOptionsResponse:
        return self._send(request, r.UpdateOrganizationFieldOptionsResponse, body=data)
