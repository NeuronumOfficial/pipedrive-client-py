import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.task import responses as r
from pipedrive_client.task import schemas as s


class PipedriveTaskClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/tasks", method="GET")
    def get_tasks(
        self, request: httpx.Request, /, *, query: s.GetTasksQuery | None = None
    ) -> r.GetTasksResponse:
        return self._send(request, r.GetTasksResponse, query=query)

    @apiendpoint(url="/api/v2/tasks", method="POST")
    def add_task(self, request: httpx.Request, /, data: s.AddTaskRequest) -> r.AddTaskResponse:
        return self._send(request, r.AddTaskResponse, body=data)

    @apiendpoint(url="/api/v2/tasks/{id}", method="GET")
    def get_task(self, request: httpx.Request, /, id: int) -> r.GetTaskResponse:
        return self._send(request, r.GetTaskResponse)

    @apiendpoint(url="/api/v2/tasks/{id}", method="PATCH")
    def update_task(
        self, request: httpx.Request, /, id: int, data: s.UpdateTaskRequest | None = None
    ) -> r.UpdateTaskResponse:
        return self._send(request, r.UpdateTaskResponse, body=data)

    @apiendpoint(url="/api/v2/tasks/{id}", method="DELETE")
    def delete_task(self, request: httpx.Request, /, id: int) -> r.DeleteTaskResponse:
        return self._send(request, r.DeleteTaskResponse)
