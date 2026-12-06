import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.note_field import responses as r


class PipedriveNoteFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/noteFields", method="GET")
    def get_note_fields(self, request: httpx.Request, /) -> r.GetNoteFieldsResponse:
        return self._send(request, r.GetNoteFieldsResponse)
