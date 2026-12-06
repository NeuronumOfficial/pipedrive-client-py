import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.channel import responses as r
from pipedrive_client.channel import schemas as s


class PipedriveChannelClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/channels", method="POST")
    def add_channel(
        self, request: httpx.Request, /, data: s.AddChannelRequest
    ) -> r.AddChannelResponse:
        """Deprecated by Pipedrive."""
        return self._send(request, r.AddChannelResponse, body=data)

    @apiendpoint(url="/api/v1/channels/{id}", method="DELETE")
    def delete_channel(self, request: httpx.Request, /, id: str) -> r.DeleteChannelResponse:
        """Deprecated by Pipedrive."""
        return self._send(request, r.DeleteChannelResponse)

    @apiendpoint(url="/api/v1/channels/messages/receive", method="POST")
    def receive_message(
        self, request: httpx.Request, /, data: s.ReceiveMessageRequest
    ) -> r.ReceiveMessageResponse:
        """Deprecated by Pipedrive."""
        return self._send(request, r.ReceiveMessageResponse, body=data)

    @apiendpoint(
        url="/api/v1/channels/{channel_id}/conversations/{conversation_id}",
        method="DELETE",
    )
    def delete_conversation(
        self, request: httpx.Request, /, channel_id: str, conversation_id: str
    ) -> r.DeleteConversationResponse:
        """Deprecated by Pipedrive."""
        return self._send(request, r.DeleteConversationResponse)
