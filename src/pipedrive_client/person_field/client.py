import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.person_field import responses as r
from pipedrive_client.person_field import schemas as s


class PipedrivePersonFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/personFields", method="DELETE")
    def delete_person_fields(
        self, request: httpx.Request, /, query: s.DeletePersonFieldsQuery
    ) -> r.DeletePersonFieldsResponse:
        return self._send(request, r.DeletePersonFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/personFields", method="GET")
    def get_person_fields(
        self, request: httpx.Request, /, *, query: s.GetPersonFieldsQuery | None = None
    ) -> r.GetPersonFieldsResponse:
        return self._send(request, r.GetPersonFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/personFields", method="POST")
    def add_person_field(
        self, request: httpx.Request, /, data: s.AddPersonFieldRequest
    ) -> r.AddPersonFieldResponse:
        return self._send(request, r.AddPersonFieldResponse, body=data)

    @apiendpoint(url="/api/v2/personFields/{field_code}", method="GET")
    def get_person_field(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        *,
        query: s.GetPersonFieldQuery | None = None,
    ) -> r.GetPersonFieldResponse:
        return self._send(request, r.GetPersonFieldResponse, query=query)

    @apiendpoint(url="/api/v2/personFields/{field_code}", method="PATCH")
    def update_person_field(
        self, request: httpx.Request, /, field_code: str, data: s.UpdatePersonFieldRequest
    ) -> r.UpdatePersonFieldResponse:
        return self._send(request, r.UpdatePersonFieldResponse, body=data)

    @apiendpoint(url="/api/v2/personFields/{field_code}", method="DELETE")
    def delete_person_field(
        self, request: httpx.Request, /, field_code: str
    ) -> r.DeletePersonFieldResponse:
        return self._send(request, r.DeletePersonFieldResponse)

    @apiendpoint(url="/api/v2/personFields/{field_code}/options", method="POST")
    def add_person_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.AddPersonFieldRequestOptionsItem],
    ) -> r.AddPersonFieldOptionsResponse:
        return self._send(request, r.AddPersonFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/personFields/{field_code}/options", method="DELETE")
    def delete_person_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.DeletePersonFieldOptionsRequestItem],
    ) -> r.DeletePersonFieldOptionsResponse:
        return self._send(request, r.DeletePersonFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/personFields/{field_code}/options", method="PATCH")
    def update_person_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.UpdatePersonFieldOptionsRequestItem],
    ) -> r.UpdatePersonFieldOptionsResponse:
        return self._send(request, r.UpdatePersonFieldOptionsResponse, body=data)
