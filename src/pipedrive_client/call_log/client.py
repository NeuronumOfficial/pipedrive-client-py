import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.call_log import responses as r
from pipedrive_client.call_log import schemas as s
from pipedrive_client.decorators import apiendpoint


class PipedriveCallLogClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/callLogs", method="POST")
    def add_call_log(
        self, request: httpx.Request, /, data: s.AddCallLogRequest
    ) -> r.AddCallLogResponse:
        return self._send(request, r.AddCallLogResponse, body=data)

    @apiendpoint(url="/api/v1/callLogs", method="GET")
    def get_user_call_logs(
        self, request: httpx.Request, /, *, query: s.GetUserCallLogsQuery | None = None
    ) -> r.GetUserCallLogsResponse:
        return self._send(request, r.GetUserCallLogsResponse, query=query)

    @apiendpoint(url="/api/v1/callLogs/{id}", method="DELETE")
    def delete_call_log(self, request: httpx.Request, /, id: str) -> r.DeleteCallLogResponse:
        return self._send(request, r.DeleteCallLogResponse)

    @apiendpoint(url="/api/v1/callLogs/{id}", method="GET")
    def get_call_log(self, request: httpx.Request, /, id: str) -> r.GetCallLogResponse:
        return self._send(request, r.GetCallLogResponse)

    @apiendpoint(url="/api/v1/callLogs/{id}/recordings", method="POST")
    def add_call_log_audio_file(
        self, request: httpx.Request, /, id: str, data: s.AddCallLogAudioFileRequest
    ) -> r.AddCallLogAudioFileResponse:
        return self._send(
            request,
            r.AddCallLogAudioFileResponse,
            body=data,
            content_type="multipart/form-data",
        )
