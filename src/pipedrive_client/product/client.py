import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.product import responses as r
from pipedrive_client.product import schemas as s


class PipedriveProductClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/products/{id}/deals", method="GET")
    def get_product_deals(
        self, request: httpx.Request, /, id: int, *, query: s.GetProductDealsQuery | None = None
    ) -> r.GetProductDealsResponse:
        return self._send(request, r.GetProductDealsResponse, query=query)

    @apiendpoint(url="/api/v1/products/{id}/files", method="GET")
    def get_product_files(
        self, request: httpx.Request, /, id: int, *, query: s.GetProductFilesQuery | None = None
    ) -> r.GetProductFilesResponse:
        return self._send(request, r.GetProductFilesResponse, query=query)

    @apiendpoint(url="/api/v1/products/{id}/permittedUsers", method="GET")
    def get_product_users(self, request: httpx.Request, /, id: int) -> r.GetProductUsersResponse:
        return self._send(request, r.GetProductUsersResponse)

    @apiendpoint(url="/api/v2/products", method="GET")
    def get_products(
        self, request: httpx.Request, /, *, query: s.GetProductsQuery | None = None
    ) -> r.GetProductsResponse:
        return self._send(request, r.GetProductsResponse, query=query)

    @apiendpoint(url="/api/v2/products", method="POST")
    def add_product(
        self, request: httpx.Request, /, data: s.AddProductRequest
    ) -> r.AddProductResponse:
        return self._send(request, r.AddProductResponse, body=data)

    @apiendpoint(url="/api/v2/products/{id}/followers", method="GET")
    def get_product_followers(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetProductFollowersQuery | None = None,
    ) -> r.GetProductFollowersResponse:
        return self._send(request, r.GetProductFollowersResponse, query=query)

    @apiendpoint(url="/api/v2/products/{id}/followers", method="POST")
    def add_product_follower(
        self, request: httpx.Request, /, id: int, data: s.AddProductFollowerRequest
    ) -> r.AddProductFollowerResponse:
        return self._send(request, r.AddProductFollowerResponse, body=data)

    @apiendpoint(url="/api/v2/products/{id}/followers/changelog", method="GET")
    def get_product_followers_changelog(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetProductFollowersChangelogQuery | None = None,
    ) -> r.GetProductFollowersChangelogResponse:
        return self._send(request, r.GetProductFollowersChangelogResponse, query=query)

    @apiendpoint(url="/api/v2/products/{id}/followers/{follower_id}", method="DELETE")
    def delete_product_follower(
        self, request: httpx.Request, /, id: int, follower_id: int
    ) -> r.DeleteProductFollowerResponse:
        return self._send(request, r.DeleteProductFollowerResponse)

    @apiendpoint(url="/api/v2/products/search", method="GET")
    def search_products(
        self, request: httpx.Request, /, query: s.SearchProductsQuery
    ) -> r.SearchProductsResponse:
        return self._send(request, r.SearchProductsResponse, query=query)

    @apiendpoint(url="/api/v2/products/{id}", method="DELETE")
    def delete_product(self, request: httpx.Request, /, id: int) -> r.DeleteProductResponse:
        return self._send(request, r.DeleteProductResponse)

    @apiendpoint(url="/api/v2/products/{id}", method="GET")
    def get_product(self, request: httpx.Request, /, id: int) -> r.GetProductResponse:
        return self._send(request, r.GetProductResponse)

    @apiendpoint(url="/api/v2/products/{id}", method="PATCH")
    def update_product(
        self, request: httpx.Request, /, id: int, data: s.UpdateProductRequest | None = None
    ) -> r.UpdateProductResponse:
        return self._send(request, r.UpdateProductResponse, body=data)

    @apiendpoint(url="/api/v2/products/{id}/duplicate", method="POST")
    def duplicate_product(self, request: httpx.Request, /, id: int) -> r.DuplicateProductResponse:
        return self._send(request, r.DuplicateProductResponse)

    @apiendpoint(url="/api/v2/products/{id}/variations", method="GET")
    def get_product_variations(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetProductVariationsQuery | None = None,
    ) -> r.GetProductVariationsResponse:
        return self._send(request, r.GetProductVariationsResponse, query=query)

    @apiendpoint(url="/api/v2/products/{id}/variations", method="POST")
    def add_product_variation(
        self, request: httpx.Request, /, id: int, data: s.AddProductVariationRequest
    ) -> r.AddProductVariationResponse:
        return self._send(request, r.AddProductVariationResponse, body=data)

    @apiendpoint(url="/api/v2/products/{id}/variations/{product_variation_id}", method="PATCH")
    def update_product_variation(
        self,
        request: httpx.Request,
        /,
        id: int,
        product_variation_id: int,
        data: s.UpdateProductVariationRequest | None = None,
    ) -> r.UpdateProductVariationResponse:
        return self._send(request, r.UpdateProductVariationResponse, body=data)

    @apiendpoint(url="/api/v2/products/{id}/variations/{product_variation_id}", method="DELETE")
    def delete_product_variation(
        self, request: httpx.Request, /, id: int, product_variation_id: int
    ) -> r.DeleteProductVariationResponse:
        return self._send(request, r.DeleteProductVariationResponse)

    @apiendpoint(url="/api/v2/products/{id}/images", method="GET")
    def get_product_image(self, request: httpx.Request, /, id: int) -> r.GetProductImageResponse:
        return self._send(request, r.GetProductImageResponse)

    @apiendpoint(url="/api/v2/products/{id}/images", method="POST")
    def upload_product_image(
        self, request: httpx.Request, /, id: int, data: s.UploadProductImageRequest
    ) -> r.UploadProductImageResponse:
        return self._send(
            request,
            r.UploadProductImageResponse,
            body=data,
            content_type="multipart/form-data",
        )

    @apiendpoint(url="/api/v2/products/{id}/images", method="PUT")
    def update_product_image(
        self, request: httpx.Request, /, id: int, data: s.UpdateProductImageRequest
    ) -> r.UpdateProductImageResponse:
        return self._send(
            request,
            r.UpdateProductImageResponse,
            body=data,
            content_type="multipart/form-data",
        )

    @apiendpoint(url="/api/v2/products/{id}/images", method="DELETE")
    def delete_product_image(
        self, request: httpx.Request, /, id: int
    ) -> r.DeleteProductImageResponse:
        return self._send(request, r.DeleteProductImageResponse)
