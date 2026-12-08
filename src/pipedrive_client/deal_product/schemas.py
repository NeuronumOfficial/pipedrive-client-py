from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealsProductsQuery(ModelBase):
    deal_ids: list[int]
    cursor: str | None = None
    limit: int | None = None
    sort_by: Literal["id", "deal_id", "add_time", "update_time", "order_nr"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealProductsQuery(ModelBase):
    cursor: str | None = None
    limit: int | None = None
    sort_by: Literal["id", "add_time", "update_time", "order_nr"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealProductRequest(ModelBase):
    product_id: int
    item_price: float
    quantity: float
    tax: float | None = None
    comments: str | None = None
    discount: float | None = None
    is_enabled: bool | None = None
    tax_method: Literal["exclusive", "inclusive", "none"] | None = None
    discount_type: Literal["percentage", "amount"] | None = None
    product_variation_id: int | None = None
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
    billing_start_date: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteManyDealProductsQuery(ModelBase):
    ids: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateDealProductRequest(ModelBase):
    product_id: int | None = None
    item_price: float | None = None
    quantity: float | None = None
    tax: float | None = None
    comments: str | None = None
    discount: float | None = None
    is_enabled: bool | None = None
    tax_method: Literal["exclusive", "inclusive", "none"] | None = None
    discount_type: Literal["percentage", "amount"] | None = None
    product_variation_id: int | None = None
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
    billing_start_date: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddManyDealProductsRequest(ModelBase):
    data: list[AddDealProductRequest]
