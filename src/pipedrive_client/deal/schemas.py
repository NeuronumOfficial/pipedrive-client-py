import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True)
class DealBase(ModelBase):
    title: str
    owner_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    pipeline_id: int | None = None
    stage_id: int | None = None
    value: float | None = None
    currency: str | None = None
    is_archived: bool | None = None
    archive_time: str | None = None
    status: str | None = None
    probability: int | None = None
    lost_reason: str | None = None
    visible_to: int | None = None
    close_time: str | None = None
    won_time: str | None = None
    lost_time: str | None = None
    expected_close_date: str | None = None
    label_ids: list[int] | None = None
    channel: int | None = None
    channel_id: str | None = None
    origin_id: str | None = None
    custom_fields: dict | None = None


@attr.define(auto_attribs=True, frozen=True)
class Deal(DealBase):
    id: int = attr.field(kw_only=True)
    creator_user_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    stage_change_time: str | None = None
    is_deleted: bool | None = None
    local_won_date: str | None = None
    local_lost_date: str | None = None
    local_close_date: str | None = None
    origin: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class NewDeal(DealBase):
    pass
