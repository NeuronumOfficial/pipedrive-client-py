import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.note import responses as r
from pipedrive_client.note import schemas as s


class PipedriveNoteClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/notes", method="GET")
    def get_notes(
        self, request: httpx.Request, /, *, query: s.GetNotesQuery | None = None
    ) -> r.GetNotesResponse:
        return self._send(request, r.GetNotesResponse, query=query)

    @apiendpoint(url="/api/v1/notes", method="POST")
    def add_note(self, request: httpx.Request, /, data: s.AddNoteRequest) -> r.AddNoteResponse:
        return self._send(request, r.AddNoteResponse, body=data)

    @apiendpoint(url="/api/v1/notes/{id}", method="DELETE")
    def delete_note(self, request: httpx.Request, /, id: int) -> r.DeleteNoteResponse:
        return self._send(request, r.DeleteNoteResponse)

    @apiendpoint(url="/api/v1/notes/{id}", method="GET")
    def get_note(self, request: httpx.Request, /, id: int) -> r.GetNoteResponse:
        return self._send(request, r.GetNoteResponse)

    @apiendpoint(url="/api/v1/notes/{id}", method="PUT")
    def update_note(
        self, request: httpx.Request, /, id: int, data: s.UpdateNoteRequest | None = None
    ) -> r.UpdateNoteResponse:
        return self._send(request, r.UpdateNoteResponse, body=data)

    @apiendpoint(url="/api/v1/notes/{id}/comments", method="GET")
    def get_note_comments(
        self, request: httpx.Request, /, id: int, *, query: s.GetNoteCommentsQuery | None = None
    ) -> r.GetNoteCommentsResponse:
        return self._send(request, r.GetNoteCommentsResponse, query=query)

    @apiendpoint(url="/api/v1/notes/{id}/comments", method="POST")
    def add_note_comment(
        self, request: httpx.Request, /, id: int, data: s.AddNoteCommentRequest
    ) -> r.AddNoteCommentResponse:
        return self._send(request, r.AddNoteCommentResponse, body=data)

    @apiendpoint(url="/api/v1/notes/{id}/comments/{comment_id}", method="GET")
    def get_comment(
        self, request: httpx.Request, /, id: int, comment_id: str
    ) -> r.GetCommentResponse:
        return self._send(request, r.GetCommentResponse)

    @apiendpoint(url="/api/v1/notes/{id}/comments/{comment_id}", method="PUT")
    def update_comment_for_note(
        self,
        request: httpx.Request,
        /,
        id: int,
        comment_id: str,
        data: s.UpdateCommentForNoteRequest,
    ) -> r.UpdateCommentForNoteResponse:
        return self._send(request, r.UpdateCommentForNoteResponse, body=data)

    @apiendpoint(url="/api/v1/notes/{id}/comments/{comment_id}", method="DELETE")
    def delete_comment(
        self, request: httpx.Request, /, id: int, comment_id: str
    ) -> r.DeleteCommentResponse:
        return self._send(request, r.DeleteCommentResponse)
