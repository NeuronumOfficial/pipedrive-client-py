import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.user import responses as r
from pipedrive_client.user import schemas as s


class PipedriveUserClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/users", method="GET")
    def get_users(self, request: httpx.Request, /) -> r.GetUsersResponse:
        return self._send(request, r.GetUsersResponse)

    @apiendpoint(url="/api/v1/users", method="POST")
    def add_user(self, request: httpx.Request, /, data: s.AddUserRequest) -> r.AddUserResponse:
        return self._send(request, r.AddUserResponse, body=data)

    @apiendpoint(url="/api/v1/users/find", method="GET")
    def find_users_by_name(
        self, request: httpx.Request, /, query: s.FindUsersByNameQuery
    ) -> r.FindUsersByNameResponse:
        return self._send(request, r.FindUsersByNameResponse, query=query)

    @apiendpoint(url="/api/v1/users/me", method="GET")
    def get_current_user(self, request: httpx.Request, /) -> r.GetCurrentUserResponse:
        return self._send(request, r.GetCurrentUserResponse)

    @apiendpoint(url="/api/v1/users/{id}", method="GET")
    def get_user(self, request: httpx.Request, /, id: int) -> r.GetUserResponse:
        return self._send(request, r.GetUserResponse)

    @apiendpoint(url="/api/v1/users/{id}", method="PUT")
    def update_user(
        self, request: httpx.Request, /, id: int, data: s.UpdateUserRequest
    ) -> r.UpdateUserResponse:
        return self._send(request, r.UpdateUserResponse, body=data)

    @apiendpoint(url="/api/v1/users/{id}/permissions", method="GET")
    def get_user_permissions(
        self, request: httpx.Request, /, id: int
    ) -> r.GetUserPermissionsResponse:
        return self._send(request, r.GetUserPermissionsResponse)

    @apiendpoint(url="/api/v1/users/{id}/roleAssignments", method="GET")
    def get_user_role_assignments(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetUserRoleAssignmentsQuery | None = None,
    ) -> r.GetUserRoleAssignmentsResponse:
        return self._send(request, r.GetUserRoleAssignmentsResponse, query=query)

    @apiendpoint(url="/api/v1/users/{id}/roleSettings", method="GET")
    def get_user_role_settings(
        self, request: httpx.Request, /, id: int
    ) -> r.GetUserRoleSettingsResponse:
        return self._send(request, r.GetUserRoleSettingsResponse)

    @apiendpoint(url="/api/v2/users/{id}/followers", method="GET")
    def get_user_followers(
        self, request: httpx.Request, /, id: int, *, query: s.GetUserFollowersQuery | None = None
    ) -> r.GetUserFollowersResponse:
        return self._send(request, r.GetUserFollowersResponse, query=query)
