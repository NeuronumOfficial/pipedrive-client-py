import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ActivityType(ModelBase):
    id: int | None = None
    name: str | None = None
    icon_key: str | None = None
    color: str | None = None
    order_nr: int | None = None
    key_string: str | None = None
    active_flag: bool | None = None
    is_custom_flag: bool | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityTypesResponse(ModelBase):
    success: bool | None = None
    data: tuple[ActivityType, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddActivityTypeResponse(ModelBase):
    success: bool | None = None
    data: ActivityType | None = None


DeleteActivityTypeResponse = AddActivityTypeResponse


UpdateActivityTypeResponse = AddActivityTypeResponse
