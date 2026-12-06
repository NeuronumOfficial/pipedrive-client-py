from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealFieldsResponseData(ModelBase):
    id: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealFieldsResponse(ModelBase):
    success: bool | None = None
    data: DeleteDealFieldsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | str | None = None
    label: str | None = None
    color: str | None = None
    update_time: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItemSubfieldsItem(ModelBase):
    field_code: str | None = None
    field_name: str | None = None
    field_type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItemUiVisibilityShowInPipelines(ModelBase):
    show_in_all: bool | None = None
    pipeline_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItemUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    projects_detail_visible_flag: bool | None = None
    show_in_pipelines: GetDealFieldsResponseDataItemUiVisibilityShowInPipelines | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItemImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItemRequiredFields(ModelBase):
    enabled: bool | None = None
    stage_ids: tuple[int, ...] | None = None
    statuses: dict[str, tuple[str, ...]] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseDataItem(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    description: str | None = None
    field_type: str | None = None
    options: tuple[GetDealFieldsResponseDataItemOptionsItem, ...] | None = None
    subfields: tuple[GetDealFieldsResponseDataItemSubfieldsItem, ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None
    ui_visibility: GetDealFieldsResponseDataItemUiVisibility | None = None
    important_fields: GetDealFieldsResponseDataItemImportantFields | None = None
    required_fields: GetDealFieldsResponseDataItemRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetDealFieldsResponseDataItem, ...] | None = None
    additional_data: GetDealFieldsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldResponse(ModelBase):
    success: bool | None = None
    data: GetDealFieldsResponseDataItem | None = None


GetDealFieldResponse = AddDealFieldResponse


UpdateDealFieldResponse = AddDealFieldResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealFieldResponseData(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    description: str | None = None
    field_type: str | None = None
    options: tuple[dict[str, Any], ...] | None = None
    subfields: tuple[dict[str, Any], ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealFieldResponse(ModelBase):
    success: bool | None = None
    data: DeleteDealFieldResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldOptionsResponseDataItem(ModelBase):
    id: int | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldOptionsResponse(ModelBase):
    success: bool | None = None
    data: tuple[AddDealFieldOptionsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


DeleteDealFieldOptionsResponse = AddDealFieldOptionsResponse


UpdateDealFieldOptionsResponse = AddDealFieldOptionsResponse
