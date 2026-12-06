from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFieldsResponseData(ModelBase):
    id: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFieldsResponse(ModelBase):
    success: bool | None = None
    data: DeletePersonFieldsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | str | None = None
    label: str | None = None
    color: str | None = None
    update_time: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItemSubfieldsItem(ModelBase):
    field_code: str | None = None
    field_name: str | None = None
    field_type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItemUiVisibilityShowInAddDealDialog(ModelBase):
    show: bool | None = None
    order: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItemUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    show_in_add_deal_dialog: (
        GetPersonFieldsResponseDataItemUiVisibilityShowInAddDealDialog | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItemImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItemRequiredFields(ModelBase):
    enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseDataItem(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[GetPersonFieldsResponseDataItemOptionsItem, ...] | None = None
    subfields: tuple[GetPersonFieldsResponseDataItemSubfieldsItem, ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None
    ui_visibility: GetPersonFieldsResponseDataItemUiVisibility | None = None
    important_fields: GetPersonFieldsResponseDataItemImportantFields | None = None
    required_fields: GetPersonFieldsResponseDataItemRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonFieldsResponseDataItem, ...] | None = None
    additional_data: GetPersonFieldsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldResponse(ModelBase):
    success: bool | None = None
    data: GetPersonFieldsResponseDataItem | None = None


GetPersonFieldResponse = AddPersonFieldResponse


UpdatePersonFieldResponse = AddPersonFieldResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFieldResponseData(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[dict[str, Any], ...] | None = None
    subfields: tuple[dict[str, Any], ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFieldResponse(ModelBase):
    success: bool | None = None
    data: DeletePersonFieldResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldOptionsResponseDataItem(ModelBase):
    id: int | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldOptionsResponse(ModelBase):
    success: bool | None = None
    data: tuple[AddPersonFieldOptionsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


DeletePersonFieldOptionsResponse = AddPersonFieldOptionsResponse


UpdatePersonFieldOptionsResponse = AddPersonFieldOptionsResponse
