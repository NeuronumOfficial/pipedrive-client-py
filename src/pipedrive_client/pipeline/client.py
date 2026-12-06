import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.pipeline import responses as r
from pipedrive_client.pipeline import schemas as s


class PipedrivePipelineClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/pipelines/{id}/conversion_statistics", method="GET")
    def get_pipeline_conversion_statistics(
        self, request: httpx.Request, /, id: int, query: s.GetPipelineConversionStatisticsQuery
    ) -> r.GetPipelineConversionStatisticsResponse:
        return self._send(request, r.GetPipelineConversionStatisticsResponse, query=query)

    @apiendpoint(url="/api/v1/pipelines/{id}/deals", method="GET")
    def get_pipeline_deals(
        self, request: httpx.Request, /, id: int, *, query: s.GetPipelineDealsQuery | None = None
    ) -> r.GetPipelineDealsResponse:
        """Deprecated by Pipedrive."""
        return self._send(request, r.GetPipelineDealsResponse, query=query)

    @apiendpoint(url="/api/v1/pipelines/{id}/movement_statistics", method="GET")
    def get_pipeline_movement_statistics(
        self, request: httpx.Request, /, id: int, query: s.GetPipelineMovementStatisticsQuery
    ) -> r.GetPipelineMovementStatisticsResponse:
        return self._send(request, r.GetPipelineMovementStatisticsResponse, query=query)

    @apiendpoint(url="/api/v2/pipelines", method="GET")
    def get_pipelines(
        self, request: httpx.Request, /, *, query: s.GetPipelinesQuery | None = None
    ) -> r.GetPipelinesResponse:
        return self._send(request, r.GetPipelinesResponse, query=query)

    @apiendpoint(url="/api/v2/pipelines", method="POST")
    def add_pipeline(
        self, request: httpx.Request, /, data: s.AddPipelineRequest
    ) -> r.AddPipelineResponse:
        return self._send(request, r.AddPipelineResponse, body=data)

    @apiendpoint(url="/api/v2/pipelines/{id}", method="DELETE")
    def delete_pipeline(self, request: httpx.Request, /, id: int) -> r.DeletePipelineResponse:
        return self._send(request, r.DeletePipelineResponse)

    @apiendpoint(url="/api/v2/pipelines/{id}", method="GET")
    def get_pipeline(self, request: httpx.Request, /, id: int) -> r.GetPipelineResponse:
        return self._send(request, r.GetPipelineResponse)

    @apiendpoint(url="/api/v2/pipelines/{id}", method="PATCH")
    def update_pipeline(
        self, request: httpx.Request, /, id: int, data: s.UpdatePipelineRequest | None = None
    ) -> r.UpdatePipelineResponse:
        return self._send(request, r.UpdatePipelineResponse, body=data)
