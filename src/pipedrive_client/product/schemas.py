from typing import Any, Literal

import attr

from pipedrive_client.base_schema import FileContent, ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductDealsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    status: Literal["open", "won", "lost", "deleted", "all_not_deleted"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFilesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    sort: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductsQuery(ModelBase):
    owner_id: int | None = None
    ids: list[int] | None = None
    custom_fields: list[str] | None = None
    filter_id: int | None = None
    cursor: str | None = None
    limit: int | None = None
    sort_by: Literal["id", "name", "add_time", "update_time"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None
    updated_since: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ProductPriceRequest(ModelBase):
    price: float
    currency: str
    cost: float | None = None
    direct_cost: float | None = None
    notes: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductRequest(ModelBase):
    name: str
    code: str | None = None
    description: str | None = None
    unit: str | None = None
    tax: float | None = None
    category: float | None = None
    owner_id: int | None = None
    is_linkable: bool | None = None
    visible_to: Literal[1, 3, 5, 7] | None = None
    prices: list[ProductPriceRequest] | None = None
    custom_fields: dict[str, Any] | None = None
    billing_frequency: (
        Literal[
            "one-time",
            "annually",
            "semi-annually",
            "quarterly",
            "monthly",
            "weekly",
        ]
        | None
    ) = None
    billing_frequency_cycles: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFollowersQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFollowerRequest(ModelBase):
    user_id: int


GetProductFollowersChangelogQuery = GetProductFollowersQuery


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProductsQuery(ModelBase):
    term: str
    fields: list[Literal["code", "custom_fields", "name"]] | None = None
    exact_match: bool | None = None
    include_fields: list[Literal["product.price"]] | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProductRequest(ModelBase):
    name: str | None = None
    code: str | None = None
    description: str | None = None
    unit: str | None = None
    tax: float | None = None
    category: float | None = None
    owner_id: int | None = None
    is_linkable: bool | None = None
    visible_to: Literal[1, 3, 5, 7] | None = None
    prices: list[ProductPriceRequest] | None = None
    custom_fields: dict[str, Any] | None = None
    billing_frequency: (
        Literal[
            "one-time",
            "annually",
            "semi-annually",
            "quarterly",
            "monthly",
            "weekly",
        ]
        | None
    ) = None
    billing_frequency_cycles: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductVariationsQuery(ModelBase):
    cursor: str | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductVariationRequest(ModelBase):
    name: str
    prices: list[ProductPriceRequest] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProductVariationRequest(ModelBase):
    name: str | None = None
    prices: list[ProductPriceRequest] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UploadProductImageRequest(ModelBase):
    data: FileContent


UpdateProductImageRequest = UploadProductImageRequest
