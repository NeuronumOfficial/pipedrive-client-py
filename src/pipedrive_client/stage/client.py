import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.stage import responses as r
from pipedrive_client.stage import schemas as s


class PipedriveStageClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/stages/{id}/deals", method="GET")
    def get_stage_deals(
        self, request: httpx.Request, /, id: int, *, query: s.GetStageDealsQuery | None = None
    ) -> r.GetStageDealsResponse:
        """Deprecated by Pipedrive."""
        return self._send(request, r.GetStageDealsResponse, query=query)

    @apiendpoint(url="/api/v2/stages", method="GET")
    def get_stages(
        self, request: httpx.Request, /, *, query: s.GetStagesQuery | None = None
    ) -> r.GetStagesResponse:
        return self._send(request, r.GetStagesResponse, query=query)

    @apiendpoint(url="/api/v2/stages", method="POST")
    def add_stage(self, request: httpx.Request, /, data: s.AddStageRequest) -> r.AddStageResponse:
        return self._send(request, r.AddStageResponse, body=data)

    @apiendpoint(url="/api/v2/stages/{id}", method="DELETE")
    def delete_stage(self, request: httpx.Request, /, id: int) -> r.DeleteStageResponse:
        return self._send(request, r.DeleteStageResponse)

    @apiendpoint(url="/api/v2/stages/{id}", method="GET")
    def get_stage(self, request: httpx.Request, /, id: int) -> r.GetStageResponse:
        return self._send(request, r.GetStageResponse)

    @apiendpoint(url="/api/v2/stages/{id}", method="PATCH")
    def update_stage(
        self, request: httpx.Request, /, id: int, data: s.UpdateStageRequest | None = None
    ) -> r.UpdateStageResponse:
        return self._send(request, r.UpdateStageResponse, body=data)
