import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.legacy_team import responses as r
from pipedrive_client.legacy_team import schemas as s


class PipedriveLegacyTeamClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/legacyTeams", method="GET")
    def get_teams(
        self, request: httpx.Request, /, *, query: s.GetTeamsQuery | None = None
    ) -> r.GetTeamsResponse:
        return self._send(request, r.GetTeamsResponse, query=query)

    @apiendpoint(url="/api/v1/legacyTeams", method="POST")
    def add_team(self, request: httpx.Request, /, data: s.AddTeamRequest) -> r.AddTeamResponse:
        return self._send(request, r.AddTeamResponse, body=data)

    @apiendpoint(url="/api/v1/legacyTeams/{id}", method="GET")
    def get_team(
        self, request: httpx.Request, /, id: int, *, query: s.GetTeamQuery | None = None
    ) -> r.GetTeamResponse:
        return self._send(request, r.GetTeamResponse, query=query)

    @apiendpoint(url="/api/v1/legacyTeams/{id}", method="PUT")
    def update_team(
        self, request: httpx.Request, /, id: int, data: s.UpdateTeamRequest | None = None
    ) -> r.UpdateTeamResponse:
        return self._send(request, r.UpdateTeamResponse, body=data)

    @apiendpoint(url="/api/v1/legacyTeams/{id}/users", method="GET")
    def get_team_users(self, request: httpx.Request, /, id: int) -> r.GetTeamUsersResponse:
        return self._send(request, r.GetTeamUsersResponse)

    @apiendpoint(url="/api/v1/legacyTeams/{id}/users", method="POST")
    def add_team_user(
        self, request: httpx.Request, /, id: int, data: s.AddTeamUserRequest
    ) -> r.AddTeamUserResponse:
        return self._send(request, r.AddTeamUserResponse, body=data)

    @apiendpoint(url="/api/v1/legacyTeams/{id}/users", method="DELETE")
    def delete_team_user(
        self, request: httpx.Request, /, id: int, data: s.DeleteTeamUserRequest
    ) -> r.DeleteTeamUserResponse:
        return self._send(request, r.DeleteTeamUserResponse, body=data)

    @apiendpoint(url="/api/v1/legacyTeams/user/{id}", method="GET")
    def get_user_teams(
        self, request: httpx.Request, /, id: int, *, query: s.GetUserTeamsQuery | None = None
    ) -> r.GetUserTeamsResponse:
        return self._send(request, r.GetUserTeamsResponse, query=query)
