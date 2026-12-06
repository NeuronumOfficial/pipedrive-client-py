import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.deal_product import responses as r
from pipedrive_client.deal_product import schemas as s


class PipedriveDealProductClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/deals/products", method="GET")
    def get_deals_products(
        self, request: httpx.Request, /, query: s.GetDealsProductsQuery
    ) -> r.GetDealsProductsResponse:
        return self._send(request, r.GetDealsProductsResponse, query=query)

    @apiendpoint(url="/api/v2/deals/{id}/products", method="GET")
    def get_deal_products(
        self, request: httpx.Request, /, id: int, *, query: s.GetDealProductsQuery | None = None
    ) -> r.GetDealProductsResponse:
        return self._send(request, r.GetDealProductsResponse, query=query)

    @apiendpoint(url="/api/v2/deals/{id}/products", method="POST")
    def add_deal_product(
        self, request: httpx.Request, /, id: int, data: s.AddDealProductRequest
    ) -> r.AddDealProductResponse:
        return self._send(request, r.AddDealProductResponse, body=data)

    @apiendpoint(url="/api/v2/deals/{id}/products", method="DELETE")
    def delete_many_deal_products(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.DeleteManyDealProductsQuery | None = None,
    ) -> r.DeleteManyDealProductsResponse:
        return self._send(request, r.DeleteManyDealProductsResponse, query=query)

    @apiendpoint(url="/api/v2/deals/{id}/products/{product_attachment_id}", method="PATCH")
    def update_deal_product(
        self,
        request: httpx.Request,
        /,
        id: int,
        product_attachment_id: int,
        data: s.UpdateDealProductRequest | None = None,
    ) -> r.UpdateDealProductResponse:
        return self._send(request, r.UpdateDealProductResponse, body=data)

    @apiendpoint(url="/api/v2/deals/{id}/products/{product_attachment_id}", method="DELETE")
    def delete_deal_product(
        self, request: httpx.Request, /, id: int, product_attachment_id: int
    ) -> r.DeleteDealProductResponse:
        return self._send(request, r.DeleteDealProductResponse)

    @apiendpoint(url="/api/v2/deals/{id}/products/bulk", method="POST")
    def add_many_deal_products(
        self, request: httpx.Request, /, id: int, data: s.AddManyDealProductsRequest
    ) -> r.AddManyDealProductsResponse:
        return self._send(request, r.AddManyDealProductsResponse, body=data)
