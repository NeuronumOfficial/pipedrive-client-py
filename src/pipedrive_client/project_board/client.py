import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.project_board import responses as r
from pipedrive_client.project_board import schemas as s


class PipedriveProjectBoardClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/boards", method="GET")
    def get_projects_boards(self, request: httpx.Request, /) -> r.GetProjectsBoardsResponse:
        return self._send(request, r.GetProjectsBoardsResponse)

    @apiendpoint(url="/api/v2/boards", method="POST")
    def add_project_board(
        self, request: httpx.Request, /, data: s.AddProjectBoardRequest
    ) -> r.AddProjectBoardResponse:
        return self._send(request, r.AddProjectBoardResponse, body=data)

    @apiendpoint(url="/api/v2/boards/{id}", method="GET")
    def get_projects_board(self, request: httpx.Request, /, id: int) -> r.GetProjectsBoardResponse:
        return self._send(request, r.GetProjectsBoardResponse)

    @apiendpoint(url="/api/v2/boards/{id}", method="PATCH")
    def update_project_board(
        self, request: httpx.Request, /, id: int, data: s.UpdateProjectBoardRequest | None = None
    ) -> r.UpdateProjectBoardResponse:
        return self._send(request, r.UpdateProjectBoardResponse, body=data)

    @apiendpoint(url="/api/v2/boards/{id}", method="DELETE")
    def delete_project_board(
        self, request: httpx.Request, /, id: int
    ) -> r.DeleteProjectBoardResponse:
        return self._send(request, r.DeleteProjectBoardResponse)
