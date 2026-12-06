import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.project_phase import responses as r
from pipedrive_client.project_phase import schemas as s


class PipedriveProjectPhaseClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/phases", method="GET")
    def get_projects_phases(
        self, request: httpx.Request, /, query: s.GetProjectsPhasesQuery
    ) -> r.GetProjectsPhasesResponse:
        return self._send(request, r.GetProjectsPhasesResponse, query=query)

    @apiendpoint(url="/api/v2/phases", method="POST")
    def add_project_phase(
        self, request: httpx.Request, /, data: s.AddProjectPhaseRequest
    ) -> r.AddProjectPhaseResponse:
        return self._send(request, r.AddProjectPhaseResponse, body=data)

    @apiendpoint(url="/api/v2/phases/{id}", method="GET")
    def get_projects_phase(self, request: httpx.Request, /, id: int) -> r.GetProjectsPhaseResponse:
        return self._send(request, r.GetProjectsPhaseResponse)

    @apiendpoint(url="/api/v2/phases/{id}", method="PATCH")
    def update_project_phase(
        self, request: httpx.Request, /, id: int, data: s.UpdateProjectPhaseRequest | None = None
    ) -> r.UpdateProjectPhaseResponse:
        return self._send(request, r.UpdateProjectPhaseResponse, body=data)

    @apiendpoint(url="/api/v2/phases/{id}", method="DELETE")
    def delete_project_phase(
        self, request: httpx.Request, /, id: int
    ) -> r.DeleteProjectPhaseResponse:
        return self._send(request, r.DeleteProjectPhaseResponse)
