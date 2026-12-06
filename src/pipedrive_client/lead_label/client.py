import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.lead_label import responses as r
from pipedrive_client.lead_label import schemas as s


class PipedriveLeadLabelClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/leadLabels", method="GET")
    def get_lead_labels(self, request: httpx.Request, /) -> r.GetLeadLabelsResponse:
        return self._send(request, r.GetLeadLabelsResponse)

    @apiendpoint(url="/api/v1/leadLabels", method="POST")
    def add_lead_label(
        self, request: httpx.Request, /, data: s.AddLeadLabelRequest
    ) -> r.AddLeadLabelResponse:
        return self._send(request, r.AddLeadLabelResponse, body=data)

    @apiendpoint(url="/api/v1/leadLabels/{id}", method="PATCH")
    def update_lead_label(
        self, request: httpx.Request, /, id: str, data: s.UpdateLeadLabelRequest | None = None
    ) -> r.UpdateLeadLabelResponse:
        return self._send(request, r.UpdateLeadLabelResponse, body=data)

    @apiendpoint(url="/api/v1/leadLabels/{id}", method="DELETE")
    def delete_lead_label(self, request: httpx.Request, /, id: str) -> r.DeleteLeadLabelResponse:
        return self._send(request, r.DeleteLeadLabelResponse)
