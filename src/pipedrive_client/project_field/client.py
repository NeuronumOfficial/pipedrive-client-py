import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.project_field import responses as r
from pipedrive_client.project_field import schemas as s


class PipedriveProjectFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/projectFields", method="GET")
    def get_project_fields(
        self, request: httpx.Request, /, *, query: s.GetProjectFieldsQuery | None = None
    ) -> r.GetProjectFieldsResponse:
        return self._send(request, r.GetProjectFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/projectFields", method="POST")
    def add_project_field(
        self, request: httpx.Request, /, data: s.AddProjectFieldRequest
    ) -> r.AddProjectFieldResponse:
        return self._send(request, r.AddProjectFieldResponse, body=data)

    @apiendpoint(url="/api/v2/projectFields/{field_code}", method="GET")
    def get_project_field(
        self, request: httpx.Request, /, field_code: str
    ) -> r.GetProjectFieldResponse:
        return self._send(request, r.GetProjectFieldResponse)

    @apiendpoint(url="/api/v2/projectFields/{field_code}", method="PATCH")
    def update_project_field(
        self, request: httpx.Request, /, field_code: str, data: s.UpdateProjectFieldRequest
    ) -> r.UpdateProjectFieldResponse:
        return self._send(request, r.UpdateProjectFieldResponse, body=data)

    @apiendpoint(url="/api/v2/projectFields/{field_code}", method="DELETE")
    def delete_project_field(
        self, request: httpx.Request, /, field_code: str
    ) -> r.DeleteProjectFieldResponse:
        return self._send(request, r.DeleteProjectFieldResponse)

    @apiendpoint(url="/api/v2/projectFields/{field_code}/options", method="POST")
    def add_project_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.AddProjectFieldRequestOptionsItem],
    ) -> r.AddProjectFieldOptionsResponse:
        return self._send(request, r.AddProjectFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/projectFields/{field_code}/options", method="DELETE")
    def delete_project_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.DeleteProjectFieldOptionsRequestItem],
    ) -> r.DeleteProjectFieldOptionsResponse:
        return self._send(request, r.DeleteProjectFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/projectFields/{field_code}/options", method="PATCH")
    def update_project_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.UpdateProjectFieldOptionsRequestItem],
    ) -> r.UpdateProjectFieldOptionsResponse:
        return self._send(request, r.UpdateProjectFieldOptionsResponse, body=data)
