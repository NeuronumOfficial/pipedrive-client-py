import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.meeting import responses as r
from pipedrive_client.meeting import schemas as s


class PipedriveMeetingClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/meetings/userProviderLinks", method="POST")
    def save_user_provider_link(
        self, request: httpx.Request, /, data: s.SaveUserProviderLinkRequest
    ) -> r.SaveUserProviderLinkResponse:
        return self._send(request, r.SaveUserProviderLinkResponse, body=data)

    @apiendpoint(url="/api/v1/meetings/userProviderLinks/{id}", method="DELETE")
    def delete_user_provider_link(
        self, request: httpx.Request, /, id: str
    ) -> r.DeleteUserProviderLinkResponse:
        return self._send(request, r.DeleteUserProviderLinkResponse)
