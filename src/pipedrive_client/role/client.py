import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.role import responses as r
from pipedrive_client.role import schemas as s


class PipedriveRoleClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/roles", method="GET")
    def get_roles(
        self, request: httpx.Request, /, *, query: s.GetRolesQuery | None = None
    ) -> r.GetRolesResponse:
        return self._send(request, r.GetRolesResponse, query=query)

    @apiendpoint(url="/api/v1/roles", method="POST")
    def add_role(self, request: httpx.Request, /, data: s.AddRoleRequest) -> r.AddRoleResponse:
        return self._send(request, r.AddRoleResponse, body=data)

    @apiendpoint(url="/api/v1/roles/{id}", method="DELETE")
    def delete_role(self, request: httpx.Request, /, id: int) -> r.DeleteRoleResponse:
        return self._send(request, r.DeleteRoleResponse)

    @apiendpoint(url="/api/v1/roles/{id}", method="GET")
    def get_role(self, request: httpx.Request, /, id: int) -> r.GetRoleResponse:
        return self._send(request, r.GetRoleResponse)

    @apiendpoint(url="/api/v1/roles/{id}", method="PUT")
    def update_role(
        self, request: httpx.Request, /, id: int, data: s.UpdateRoleRequest | None = None
    ) -> r.UpdateRoleResponse:
        return self._send(request, r.UpdateRoleResponse, body=data)

    @apiendpoint(url="/api/v1/roles/{id}/assignments", method="DELETE")
    def delete_role_assignment(
        self, request: httpx.Request, /, id: int, data: s.DeleteRoleAssignmentRequest
    ) -> r.DeleteRoleAssignmentResponse:
        return self._send(request, r.DeleteRoleAssignmentResponse, body=data)

    @apiendpoint(url="/api/v1/roles/{id}/assignments", method="GET")
    def get_role_assignments(
        self, request: httpx.Request, /, id: int, *, query: s.GetRoleAssignmentsQuery | None = None
    ) -> r.GetRoleAssignmentsResponse:
        return self._send(request, r.GetRoleAssignmentsResponse, query=query)

    @apiendpoint(url="/api/v1/roles/{id}/assignments", method="POST")
    def add_role_assignment(
        self, request: httpx.Request, /, id: int, data: s.AddRoleAssignmentRequest
    ) -> r.AddRoleAssignmentResponse:
        return self._send(request, r.AddRoleAssignmentResponse, body=data)

    @apiendpoint(url="/api/v1/roles/{id}/settings", method="GET")
    def get_role_settings(self, request: httpx.Request, /, id: int) -> r.GetRoleSettingsResponse:
        return self._send(request, r.GetRoleSettingsResponse)

    @apiendpoint(url="/api/v1/roles/{id}/settings", method="POST")
    def add_or_update_role_setting(
        self, request: httpx.Request, /, id: int, data: s.AddOrUpdateRoleSettingRequest
    ) -> r.AddOrUpdateRoleSettingResponse:
        return self._send(request, r.AddOrUpdateRoleSettingResponse, body=data)

    @apiendpoint(url="/api/v1/roles/{id}/pipelines", method="GET")
    def get_role_pipelines(
        self, request: httpx.Request, /, id: int, *, query: s.GetRolePipelinesQuery | None = None
    ) -> r.GetRolePipelinesResponse:
        return self._send(request, r.GetRolePipelinesResponse, query=query)

    @apiendpoint(url="/api/v1/roles/{id}/pipelines", method="PUT")
    def update_role_pipelines(
        self, request: httpx.Request, /, id: int, data: s.UpdateRolePipelinesRequest
    ) -> r.UpdateRolePipelinesResponse:
        return self._send(request, r.UpdateRolePipelinesResponse, body=data)
