import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.recent import responses as r
from pipedrive_client.recent import schemas as s


class PipedriveRecentClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/recents", method="GET")
    def get_recents(
        self, request: httpx.Request, /, query: s.GetRecentsQuery
    ) -> r.GetRecentsResponse:
        return self._send(request, r.GetRecentsResponse, query=query)
