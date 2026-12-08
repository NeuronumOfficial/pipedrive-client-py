import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.file import responses as r
from pipedrive_client.file import schemas as s


class PipedriveFileClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/files", method="GET")
    def get_files(
        self, request: httpx.Request, /, *, query: s.GetFilesQuery | None = None
    ) -> r.GetFilesResponse:
        return self._send(request, r.GetFilesResponse, query=query)

    @apiendpoint(url="/api/v1/files", method="POST")
    def add_file(self, request: httpx.Request, /, data: s.AddFileRequest) -> r.AddFileResponse:
        return self._send(
            request,
            r.AddFileResponse,
            body=data,
            content_type="multipart/form-data",
        )

    @apiendpoint(url="/api/v1/files/remote", method="POST")
    def add_file_and_link_it(
        self, request: httpx.Request, /, data: s.AddFileAndLinkItRequest
    ) -> r.AddFileAndLinkItResponse:
        return self._send(
            request,
            r.AddFileAndLinkItResponse,
            body=data,
            content_type="application/x-www-form-urlencoded",
        )

    @apiendpoint(url="/api/v1/files/remoteLink", method="POST")
    def link_file_to_item(
        self, request: httpx.Request, /, data: s.LinkFileToItemRequest
    ) -> r.LinkFileToItemResponse:
        return self._send(
            request,
            r.LinkFileToItemResponse,
            body=data,
            content_type="application/x-www-form-urlencoded",
        )

    @apiendpoint(url="/api/v1/files/{id}", method="DELETE")
    def delete_file(self, request: httpx.Request, /, id: int) -> r.DeleteFileResponse:
        return self._send(request, r.DeleteFileResponse)

    @apiendpoint(url="/api/v1/files/{id}", method="GET")
    def get_file(self, request: httpx.Request, /, id: int) -> r.GetFileResponse:
        return self._send(request, r.GetFileResponse)

    @apiendpoint(url="/api/v1/files/{id}", method="PUT")
    def update_file(
        self, request: httpx.Request, /, id: int, data: s.UpdateFileRequest | None = None
    ) -> r.UpdateFileResponse:
        return self._send(
            request,
            r.UpdateFileResponse,
            body=data,
            content_type="application/x-www-form-urlencoded",
        )

    @apiendpoint(url="/api/v1/files/{id}/download", method="GET")
    def download_file(self, request: httpx.Request, /, id: int) -> bytes:
        return self._request(request, binary=True)
