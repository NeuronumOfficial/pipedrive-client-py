import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.activity_field import responses as r
from pipedrive_client.activity_field import schemas as s


class PipedriveActivityFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/activityFields", method="GET")
    def get_activity_fields(
        self, request: httpx.Request, /, *, query: s.GetActivityFieldsQuery | None = None
    ) -> r.GetActivityFieldsResponse:
        return self._send(request, r.GetActivityFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/activityFields/{field_code}", method="GET")
    def get_activity_field(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        *,
        query: s.GetActivityFieldQuery | None = None,
    ) -> r.GetActivityFieldResponse:
        return self._send(request, r.GetActivityFieldResponse, query=query)
