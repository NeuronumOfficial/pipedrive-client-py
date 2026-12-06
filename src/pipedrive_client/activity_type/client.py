import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.activity_type import responses as r
from pipedrive_client.activity_type import schemas as s


class PipedriveActivityTypeClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/activityTypes", method="GET")
    def get_activity_types(self, request: httpx.Request, /) -> r.GetActivityTypesResponse:
        return self._send(request, r.GetActivityTypesResponse)

    @apiendpoint(url="/api/v1/activityTypes", method="POST")
    def add_activity_type(
        self, request: httpx.Request, /, data: s.AddActivityTypeRequest
    ) -> r.AddActivityTypeResponse:
        return self._send(request, r.AddActivityTypeResponse, body=data)

    @apiendpoint(url="/api/v1/activityTypes/{id}", method="DELETE")
    def delete_activity_type(
        self, request: httpx.Request, /, id: int
    ) -> r.DeleteActivityTypeResponse:
        return self._send(request, r.DeleteActivityTypeResponse)

    @apiendpoint(url="/api/v1/activityTypes/{id}", method="PUT")
    def update_activity_type(
        self, request: httpx.Request, /, id: int, data: s.UpdateActivityTypeRequest | None = None
    ) -> r.UpdateActivityTypeResponse:
        return self._send(request, r.UpdateActivityTypeResponse, body=data)
