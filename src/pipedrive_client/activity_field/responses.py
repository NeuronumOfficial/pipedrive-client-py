import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | str | None = None
    label: str | None = None
    color: str | None = None
    update_time: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseDataItemSubfieldsItem(ModelBase):
    field_code: str | None = None
    field_name: str | None = None
    field_type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseDataItemUiVisibilityShowInActivityTypes(ModelBase):
    show_in_all: bool | None = None
    activity_type_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseDataItemUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    show_in_activity_types: (
        GetActivityFieldsResponseDataItemUiVisibilityShowInActivityTypes | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseDataItemRequiredOnCreation(ModelBase):
    required_in_all: bool | None = None
    activity_type_ids: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseDataItem(ModelBase):
    field_name: str | None = None
    field_code: str | None = None
    field_type: str | None = None
    options: tuple[GetActivityFieldsResponseDataItemOptionsItem, ...] | None = None
    subfields: tuple[GetActivityFieldsResponseDataItemSubfieldsItem, ...] | None = None
    is_custom_field: bool | None = None
    is_optional_response_field: bool | None = None
    ui_visibility: GetActivityFieldsResponseDataItemUiVisibility | None = None
    required_on_creation: GetActivityFieldsResponseDataItemRequiredOnCreation | None = None
    required_on_completion: GetActivityFieldsResponseDataItemRequiredOnCreation | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetActivityFieldsResponseDataItem, ...] | None = None
    additional_data: GetActivityFieldsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldResponse(ModelBase):
    success: bool | None = None
    data: GetActivityFieldsResponseDataItem | None = None
