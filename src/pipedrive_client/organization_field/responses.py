from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFieldsResponseData(ModelBase):
    id: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFieldsResponse(ModelBase):
    success: bool | None = None
    data: DeleteOrganizationFieldsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | str | None = None
    label: str | None = None
    color: str | None = None
    update_time: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItemSubfieldsItem(ModelBase):
    field_code: str | None = None
    field_name: str | None = None
    field_type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItemUiVisibilityShowInAddDealDialog(ModelBase):
    show: bool | None = None
    order: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItemUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    org_detail_visible_flag: bool | None = None
    person_detail_visible_flag: bool | None = None
    deal_detail_visible_flag: bool | None = None
    show_in_add_deal_dialog: (
        GetOrganizationFieldsResponseDataItemUiVisibilityShowInAddDealDialog | None
    ) = None
    show_in_add_person_dialog: (
        GetOrganizationFieldsResponseDataItemUiVisibilityShowInAddDealDialog | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItemImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItemRequiredFields(ModelBase):
    enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseDataItem(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[GetOrganizationFieldsResponseDataItemOptionsItem, ...] | None = None
    subfields: tuple[GetOrganizationFieldsResponseDataItemSubfieldsItem, ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None
    ui_visibility: GetOrganizationFieldsResponseDataItemUiVisibility | None = None
    important_fields: GetOrganizationFieldsResponseDataItemImportantFields | None = None
    required_fields: GetOrganizationFieldsResponseDataItemRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationFieldsResponseDataItem, ...] | None = None
    additional_data: GetOrganizationFieldsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldResponse(ModelBase):
    success: bool | None = None
    data: GetOrganizationFieldsResponseDataItem | None = None


GetOrganizationFieldResponse = AddOrganizationFieldResponse


UpdateOrganizationFieldResponse = AddOrganizationFieldResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFieldResponseData(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[dict[str, Any], ...] | None = None
    subfields: tuple[dict[str, Any], ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFieldResponse(ModelBase):
    success: bool | None = None
    data: DeleteOrganizationFieldResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldOptionsResponseDataItem(ModelBase):
    id: int | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldOptionsResponse(ModelBase):
    success: bool | None = None
    data: tuple[AddOrganizationFieldOptionsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


DeleteOrganizationFieldOptionsResponse = AddOrganizationFieldOptionsResponse


UpdateOrganizationFieldOptionsResponse = AddOrganizationFieldOptionsResponse
