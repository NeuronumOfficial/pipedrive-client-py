import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealsProductsResponseDataItem(ModelBase):
    id: int | None = None
    sum: float | None = None
    tax: float | None = None
    deal_id: int | None = None
    name: str | None = None
    product_id: int | None = None
    product_variation_id: int | None = None
    order_nr: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    comments: str | None = None
    currency: str | None = None
    discount: float | None = None
    discount_type: str | None = None
    quantity: float | None = None
    item_price: float | None = None
    tax_method: str | None = None
    is_enabled: bool | None = None
    billing_frequency: str | None = None
    billing_frequency_cycles: int | None = None
    billing_start_date: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealsProductsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealsProductsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetDealsProductsResponseDataItem, ...] | None = None
    additional_data: GetDealsProductsResponseAdditionalData | None = None


GetDealProductsResponse = GetDealsProductsResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealProductResponse(ModelBase):
    success: bool | None = None
    data: GetDealsProductsResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteManyDealProductsResponseData(ModelBase):
    ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteManyDealProductsResponseAdditionalData(ModelBase):
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteManyDealProductsResponse(ModelBase):
    success: bool | None = None
    data: DeleteManyDealProductsResponseData | None = None
    additional_data: DeleteManyDealProductsResponseAdditionalData | None = None


UpdateDealProductResponse = AddDealProductResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealProductResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealProductResponse(ModelBase):
    success: bool | None = None
    data: DeleteDealProductResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddManyDealProductsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetDealsProductsResponseDataItem, ...] | None = None
