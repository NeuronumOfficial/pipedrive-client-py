import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.user_connection import responses as r


class PipedriveUserConnectionClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/userConnections", method="GET")
    def get_user_connections(self, request: httpx.Request, /) -> r.GetUserConnectionsResponse:
        return self._send(request, r.GetUserConnectionsResponse)
