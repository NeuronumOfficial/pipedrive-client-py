import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.activity import responses as r
from pipedrive_client.activity import schemas as s


class PipedriveActivityClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/activities", method="GET")
    def get_activities(
        self, request: httpx.Request, /, *, query: s.GetActivitiesQuery | None = None
    ) -> r.GetActivitiesResponse:
        return self._send(request, r.GetActivitiesResponse, query=query)

    @apiendpoint(url="/api/v2/activities", method="POST")
    def add_activity(
        self, request: httpx.Request, /, data: s.AddActivityRequest | None = None
    ) -> r.AddActivityResponse:
        return self._send(request, r.AddActivityResponse, body=data)

    @apiendpoint(url="/api/v2/activities/{id}", method="DELETE")
    def delete_activity(self, request: httpx.Request, /, id: int) -> r.DeleteActivityResponse:
        return self._send(request, r.DeleteActivityResponse)

    @apiendpoint(url="/api/v2/activities/{id}", method="GET")
    def get_activity(
        self, request: httpx.Request, /, id: int, *, query: s.GetActivityQuery | None = None
    ) -> r.GetActivityResponse:
        return self._send(request, r.GetActivityResponse, query=query)

    @apiendpoint(url="/api/v2/activities/{id}", method="PATCH")
    def update_activity(
        self, request: httpx.Request, /, id: int, data: s.UpdateActivityRequest | None = None
    ) -> r.UpdateActivityResponse:
        return self._send(request, r.UpdateActivityResponse, body=data)
