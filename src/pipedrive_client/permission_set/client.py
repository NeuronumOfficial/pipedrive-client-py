import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.permission_set import responses as r
from pipedrive_client.permission_set import schemas as s


class PipedrivePermissionSetClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/permissionSets", method="GET")
    def get_permission_sets(
        self, request: httpx.Request, /, *, query: s.GetPermissionSetsQuery | None = None
    ) -> r.GetPermissionSetsResponse:
        return self._send(request, r.GetPermissionSetsResponse, query=query)

    @apiendpoint(url="/api/v1/permissionSets/{id}", method="GET")
    def get_permission_set(self, request: httpx.Request, /, id: str) -> r.GetPermissionSetResponse:
        return self._send(request, r.GetPermissionSetResponse)

    @apiendpoint(url="/api/v1/permissionSets/{id}/assignments", method="GET")
    def get_permission_set_assignments(
        self,
        request: httpx.Request,
        /,
        id: str,
        *,
        query: s.GetPermissionSetAssignmentsQuery | None = None,
    ) -> r.GetPermissionSetAssignmentsResponse:
        return self._send(request, r.GetPermissionSetAssignmentsResponse, query=query)
