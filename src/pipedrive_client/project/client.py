import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.project import responses as r
from pipedrive_client.project import schemas as s


class PipedriveProjectClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/projects/{id}/plan", method="GET")
    def get_project_plan(self, request: httpx.Request, /, id: int) -> r.GetProjectPlanResponse:
        return self._send(request, r.GetProjectPlanResponse)

    @apiendpoint(url="/api/v1/projects/{id}/plan/activities/{activity_id}", method="PUT")
    def put_project_plan_activity(
        self,
        request: httpx.Request,
        /,
        id: int,
        activity_id: int,
        data: s.PutProjectPlanActivityRequest | None = None,
    ) -> r.PutProjectPlanActivityResponse:
        return self._send(request, r.PutProjectPlanActivityResponse, body=data)

    @apiendpoint(url="/api/v1/projects/{id}/plan/tasks/{task_id}", method="PUT")
    def put_project_plan_task(
        self,
        request: httpx.Request,
        /,
        id: int,
        task_id: int,
        data: s.PutProjectPlanTaskRequest | None = None,
    ) -> r.PutProjectPlanTaskResponse:
        return self._send(request, r.PutProjectPlanTaskResponse, body=data)

    @apiendpoint(url="/api/v1/projects/{id}/groups", method="GET")
    def get_project_groups(self, request: httpx.Request, /, id: int) -> r.GetProjectGroupsResponse:
        return self._send(request, r.GetProjectGroupsResponse)

    @apiendpoint(url="/api/v1/projects/{id}/tasks", method="GET")
    def get_project_tasks(self, request: httpx.Request, /, id: int) -> r.GetProjectTasksResponse:
        return self._send(request, r.GetProjectTasksResponse)

    @apiendpoint(url="/api/v1/projects/{id}/activities", method="GET")
    def get_project_activities(
        self, request: httpx.Request, /, id: int
    ) -> r.GetProjectActivitiesResponse:
        return self._send(request, r.GetProjectActivitiesResponse)

    @apiendpoint(url="/api/v2/projects", method="GET")
    def get_projects(
        self, request: httpx.Request, /, *, query: s.GetProjectsQuery | None = None
    ) -> r.GetProjectsResponse:
        return self._send(request, r.GetProjectsResponse, query=query)

    @apiendpoint(url="/api/v2/projects", method="POST")
    def add_project(
        self, request: httpx.Request, /, data: s.AddProjectRequest
    ) -> r.AddProjectResponse:
        return self._send(request, r.AddProjectResponse, body=data)

    @apiendpoint(url="/api/v2/projects/archived", method="GET")
    def get_archived_projects(
        self, request: httpx.Request, /, *, query: s.GetArchivedProjectsQuery | None = None
    ) -> r.GetArchivedProjectsResponse:
        return self._send(request, r.GetArchivedProjectsResponse, query=query)

    @apiendpoint(url="/api/v2/projects/{id}", method="GET")
    def get_project(self, request: httpx.Request, /, id: int) -> r.GetProjectResponse:
        return self._send(request, r.GetProjectResponse)

    @apiendpoint(url="/api/v2/projects/{id}", method="PATCH")
    def update_project(
        self, request: httpx.Request, /, id: int, data: s.UpdateProjectRequest | None = None
    ) -> r.UpdateProjectResponse:
        return self._send(request, r.UpdateProjectResponse, body=data)

    @apiendpoint(url="/api/v2/projects/{id}", method="DELETE")
    def delete_project(self, request: httpx.Request, /, id: int) -> r.DeleteProjectResponse:
        return self._send(request, r.DeleteProjectResponse)

    @apiendpoint(url="/api/v2/projects/search", method="GET")
    def search_projects(
        self, request: httpx.Request, /, query: s.SearchProjectsQuery
    ) -> r.SearchProjectsResponse:
        return self._send(request, r.SearchProjectsResponse, query=query)

    @apiendpoint(url="/api/v2/projects/{id}/archive", method="POST")
    def archive_project(self, request: httpx.Request, /, id: int) -> r.ArchiveProjectResponse:
        return self._send(request, r.ArchiveProjectResponse)

    @apiendpoint(url="/api/v2/projects/{id}/permittedUsers", method="GET")
    def get_project_users(self, request: httpx.Request, /, id: int) -> r.GetProjectUsersResponse:
        return self._send(request, r.GetProjectUsersResponse)

    @apiendpoint(url="/api/v2/projects/{id}/changelog", method="GET")
    def get_project_changelog(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetProjectChangelogQuery | None = None,
    ) -> r.GetProjectChangelogResponse:
        return self._send(request, r.GetProjectChangelogResponse, query=query)
