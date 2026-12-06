import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFiltersResponseData(ModelBase):
    id: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFiltersResponse(ModelBase):
    success: bool | None = None
    data: DeleteFiltersResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFiltersResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    filter_code: str | None = None
    is_editable: bool | None = None
    active_flag: bool | None = None
    type: str | None = None
    temporary_flag: bool | None = None
    user_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    visible_to: str | None = None
    last_used_time: str | None = None
    custom_view_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFiltersResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetFiltersResponseDataItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FilterConditionsConditionsItemConditionsItem(ModelBase):
    object: str | None = None
    field_id: str | None = None
    operator: str | None = None
    value: str | None = None
    extra_value: str | None = None
    json_value_flag: bool | None = None
    field_code: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FilterConditionsConditionsItem(ModelBase):
    glue: str | None = None
    conditions: tuple[FilterConditionsConditionsItemConditionsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FilterConditions(ModelBase):
    glue: str | None = None
    conditions: tuple[FilterConditionsConditionsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Filter(ModelBase):
    id: int | None = None
    name: str | None = None
    filter_code: str | None = None
    is_editable: bool | None = None
    active_flag: bool | None = None
    type: str | None = None
    temporary_flag: bool | None = None
    user_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    visible_to: str | None = None
    last_used_time: str | None = None
    custom_view_id: int | None = None
    conditions: FilterConditions | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddFilterResponse(ModelBase):
    success: bool | None = None
    data: Filter | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFilterHelpersResponse(ModelBase):
    pass


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFilterResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFilterResponse(ModelBase):
    success: bool | None = None
    data: DeleteFilterResponseData | None = None


GetFilterResponse = AddFilterResponse


UpdateFilterResponse = AddFilterResponse
