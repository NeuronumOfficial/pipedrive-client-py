from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFieldsResponseData(ModelBase):
    id: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFieldsResponse(ModelBase):
    success: bool | None = None
    data: DeleteProductFieldsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | str | None = None
    label: str | None = None
    color: str | None = None
    update_time: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsResponseDataItemSubfieldsItem(ModelBase):
    field_code: str | None = None
    field_name: str | None = None
    field_type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsResponseDataItemUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsResponseDataItem(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[GetProductFieldsResponseDataItemOptionsItem, ...] | None = None
    subfields: tuple[GetProductFieldsResponseDataItemSubfieldsItem, ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None
    ui_visibility: GetProductFieldsResponseDataItemUiVisibility | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProductFieldsResponseDataItem, ...] | None = None
    additional_data: GetProductFieldsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFieldResponse(ModelBase):
    success: bool | None = None
    data: GetProductFieldsResponseDataItem | None = None


GetProductFieldResponse = AddProductFieldResponse


UpdateProductFieldResponse = AddProductFieldResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFieldResponseData(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[dict[str, Any], ...] | None = None
    subfields: tuple[dict[str, Any], ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFieldResponse(ModelBase):
    success: bool | None = None
    data: DeleteProductFieldResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFieldOptionsResponseDataItem(ModelBase):
    id: int | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFieldOptionsResponse(ModelBase):
    success: bool | None = None
    data: tuple[AddProductFieldOptionsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


DeleteProductFieldOptionsResponse = AddProductFieldOptionsResponse


UpdateProductFieldOptionsResponse = AddProductFieldOptionsResponse
