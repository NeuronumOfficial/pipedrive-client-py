import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.product_field import responses as r
from pipedrive_client.product_field import schemas as s


class PipedriveProductFieldClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/productFields", method="DELETE")
    def delete_product_fields(
        self, request: httpx.Request, /, query: s.DeleteProductFieldsQuery
    ) -> r.DeleteProductFieldsResponse:
        return self._send(request, r.DeleteProductFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/productFields", method="GET")
    def get_product_fields(
        self, request: httpx.Request, /, *, query: s.GetProductFieldsQuery | None = None
    ) -> r.GetProductFieldsResponse:
        return self._send(request, r.GetProductFieldsResponse, query=query)

    @apiendpoint(url="/api/v2/productFields", method="POST")
    def add_product_field(
        self, request: httpx.Request, /, data: s.AddProductFieldRequest
    ) -> r.AddProductFieldResponse:
        return self._send(request, r.AddProductFieldResponse, body=data)

    @apiendpoint(url="/api/v2/productFields/{field_code}", method="GET")
    def get_product_field(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        *,
        query: s.GetProductFieldQuery | None = None,
    ) -> r.GetProductFieldResponse:
        return self._send(request, r.GetProductFieldResponse, query=query)

    @apiendpoint(url="/api/v2/productFields/{field_code}", method="PATCH")
    def update_product_field(
        self, request: httpx.Request, /, field_code: str, data: s.UpdateProductFieldRequest
    ) -> r.UpdateProductFieldResponse:
        return self._send(request, r.UpdateProductFieldResponse, body=data)

    @apiendpoint(url="/api/v2/productFields/{field_code}", method="DELETE")
    def delete_product_field(
        self, request: httpx.Request, /, field_code: str
    ) -> r.DeleteProductFieldResponse:
        return self._send(request, r.DeleteProductFieldResponse)

    @apiendpoint(url="/api/v2/productFields/{field_code}/options", method="POST")
    def add_product_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.AddProductFieldRequestOptionsItem],
    ) -> r.AddProductFieldOptionsResponse:
        return self._send(request, r.AddProductFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/productFields/{field_code}/options", method="DELETE")
    def delete_product_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.DeleteProductFieldOptionsRequestItem],
    ) -> r.DeleteProductFieldOptionsResponse:
        return self._send(request, r.DeleteProductFieldOptionsResponse, body=data)

    @apiendpoint(url="/api/v2/productFields/{field_code}/options", method="PATCH")
    def update_product_field_options(
        self,
        request: httpx.Request,
        /,
        field_code: str,
        data: list[s.UpdateProductFieldOptionsRequestItem],
    ) -> r.UpdateProductFieldOptionsResponse:
        return self._send(request, r.UpdateProductFieldOptionsResponse, body=data)
