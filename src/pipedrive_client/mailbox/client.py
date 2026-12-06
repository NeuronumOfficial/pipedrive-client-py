import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.mailbox import responses as r
from pipedrive_client.mailbox import schemas as s


class PipedriveMailboxClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/mailbox/mailMessages/{id}", method="GET")
    def get_mail_message(
        self, request: httpx.Request, /, id: int, *, query: s.GetMailMessageQuery | None = None
    ) -> r.GetMailMessageResponse:
        return self._send(request, r.GetMailMessageResponse, query=query)

    @apiendpoint(url="/api/v1/mailbox/mailThreads", method="GET")
    def get_mail_threads(
        self, request: httpx.Request, /, query: s.GetMailThreadsQuery
    ) -> r.GetMailThreadsResponse:
        return self._send(request, r.GetMailThreadsResponse, query=query)

    @apiendpoint(url="/api/v1/mailbox/mailThreads/{id}", method="DELETE")
    def delete_mail_thread(self, request: httpx.Request, /, id: int) -> r.DeleteMailThreadResponse:
        return self._send(request, r.DeleteMailThreadResponse)

    @apiendpoint(url="/api/v1/mailbox/mailThreads/{id}", method="GET")
    def get_mail_thread(self, request: httpx.Request, /, id: int) -> r.GetMailThreadResponse:
        return self._send(request, r.GetMailThreadResponse)

    @apiendpoint(url="/api/v1/mailbox/mailThreads/{id}", method="PUT")
    def update_mail_thread_details(
        self,
        request: httpx.Request,
        /,
        id: int,
        data: s.UpdateMailThreadDetailsRequest | None = None,
    ) -> r.UpdateMailThreadDetailsResponse:
        return self._send(
            request,
            r.UpdateMailThreadDetailsResponse,
            body=data,
            content_type="application/x-www-form-urlencoded",
        )

    @apiendpoint(url="/api/v1/mailbox/mailThreads/{id}/mailMessages", method="GET")
    def get_mail_thread_messages(
        self, request: httpx.Request, /, id: int
    ) -> r.GetMailThreadMessagesResponse:
        return self._send(request, r.GetMailThreadMessagesResponse)
