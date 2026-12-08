import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.goal import responses as r
from pipedrive_client.goal import schemas as s


class PipedriveGoalClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/goals", method="POST")
    def add_goal(self, request: httpx.Request, /, data: s.AddGoalRequest) -> r.AddGoalResponse:
        return self._send(request, r.AddGoalResponse, body=data)

    @apiendpoint(url="/api/v1/goals/find", method="GET")
    def get_goals(
        self, request: httpx.Request, /, *, query: s.GetGoalsQuery | None = None
    ) -> r.GetGoalsResponse:
        return self._send(request, r.GetGoalsResponse, query=query)

    @apiendpoint(url="/api/v1/goals/{id}", method="PUT")
    def update_goal(
        self, request: httpx.Request, /, id: str, data: s.UpdateGoalRequest | None = None
    ) -> r.UpdateGoalResponse:
        return self._send(request, r.UpdateGoalResponse, body=data)

    @apiendpoint(url="/api/v1/goals/{id}", method="DELETE")
    def delete_goal(self, request: httpx.Request, /, id: str) -> r.DeleteGoalResponse:
        return self._send(request, r.DeleteGoalResponse)

    @apiendpoint(url="/api/v1/goals/{id}/results", method="GET")
    def get_goal_result(
        self, request: httpx.Request, /, id: str, query: s.GetGoalResultQuery
    ) -> r.GetGoalResultResponse:
        return self._send(request, r.GetGoalResultResponse, query=query)
