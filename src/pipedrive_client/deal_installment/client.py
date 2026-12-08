import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.deal_installment import responses as r
from pipedrive_client.deal_installment import schemas as s
from pipedrive_client.decorators import apiendpoint


class PipedriveDealInstallmentClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/deals/installments", method="GET")
    def get_installments(
        self, request: httpx.Request, /, query: s.GetInstallmentsQuery
    ) -> r.GetInstallmentsResponse:
        return self._send(request, r.GetInstallmentsResponse, query=query)

    @apiendpoint(url="/api/v2/deals/{id}/installments", method="POST")
    def post_installment(
        self, request: httpx.Request, /, id: int, data: s.PostInstallmentRequest
    ) -> r.PostInstallmentResponse:
        return self._send(request, r.PostInstallmentResponse, body=data)

    @apiendpoint(url="/api/v2/deals/{id}/installments/{installment_id}", method="PATCH")
    def update_installment(
        self,
        request: httpx.Request,
        /,
        id: int,
        installment_id: int,
        data: s.UpdateInstallmentRequest | None = None,
    ) -> r.UpdateInstallmentResponse:
        return self._send(request, r.UpdateInstallmentResponse, body=data)

    @apiendpoint(url="/api/v2/deals/{id}/installments/{installment_id}", method="DELETE")
    def delete_installment(
        self, request: httpx.Request, /, id: int, installment_id: int
    ) -> r.DeleteInstallmentResponse:
        return self._send(request, r.DeleteInstallmentResponse)
