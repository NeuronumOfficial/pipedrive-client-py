from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | str | None = None
    label: str | None = None
    color: str | None = None
    update_time: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseDataItemSubfieldsItem(ModelBase):
    field_code: str | None = None
    field_name: str | None = None
    field_type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseDataItemUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseDataItemImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseDataItemRequiredFields(ModelBase):
    enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseDataItem(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[GetProjectFieldsResponseDataItemOptionsItem, ...] | None = None
    subfields: tuple[GetProjectFieldsResponseDataItemSubfieldsItem, ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None
    ui_visibility: GetProjectFieldsResponseDataItemUiVisibility | None = None
    important_fields: GetProjectFieldsResponseDataItemImportantFields | None = None
    required_fields: GetProjectFieldsResponseDataItemRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProjectFieldsResponseDataItem, ...] | None = None
    additional_data: GetProjectFieldsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldResponse(ModelBase):
    success: bool | None = None
    data: GetProjectFieldsResponseDataItem | None = None


GetProjectFieldResponse = AddProjectFieldResponse


UpdateProjectFieldResponse = AddProjectFieldResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectFieldResponseData(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[dict[str, Any], ...] | None = None
    subfields: tuple[dict[str, Any], ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectFieldResponse(ModelBase):
    success: bool | None = None
    data: DeleteProjectFieldResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldOptionsResponseDataItem(ModelBase):
    id: int | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldOptionsResponse(ModelBase):
    success: bool | None = None
    data: tuple[AddProjectFieldOptionsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


DeleteProjectFieldOptionsResponse = AddProjectFieldOptionsResponse


UpdateProjectFieldOptionsResponse = AddProjectFieldOptionsResponse
