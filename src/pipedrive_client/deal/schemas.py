from typing import Literal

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
    origin_id: str | None = None
    source_lead_id: str | None = None
    arr: float | None = None
    mrr: float | None = None
    acv: float | None = None
    next_activity_id: int | None = None
    last_activity_id: int | None = None
    first_won_time: str | None = None
    products_count: int | None = None
    files_count: int | None = None
    notes_count: int | None = None
    followers_count: int | None = None
    email_messages_count: int | None = None
    activities_count: int | None = None
    done_activities_count: int | None = None
    undone_activities_count: int | None = None
    participants_count: int | None = None
    last_incoming_mail_time: str | None = None
    last_outgoing_mail_time: str | None = None
    smart_bcc_email: str | None = None
    labels: list[dict[str, str | int]] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class NewDeal(DealBase):
    origin_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateDeal(DealBase):
    title: str | None = None
    is_deleted: Literal[False] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class NewDiscount(ModelBase):
    description: str
    amount: float = attr.field(validator=attr.validators.gt(0))
    type: Literal["percentage", "amount"] = attr.field(
        validator=attr.validators.in_(("percentage", "amount"))
    )


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateDiscount(ModelBase):
    description: str | None = None
    amount: float | None = attr.field(
        default=None, validator=attr.validators.optional(attr.validators.gt(0))
    )
    type: Literal["percentage", "amount"] | None = attr.field(
        default=None,
        validator=attr.validators.optional(attr.validators.in_(("percentage", "amount"))),
    )


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class CursorQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OffsetQuery(ModelBase):
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealDetailQuery(ModelBase):
    include_fields: list[str] | None = None
    custom_fields: list[str] | None = None
    include_option_labels: bool | None = None
    include_labels: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ArchivedDealListQuery(CursorQuery):
    include_fields: list[str] | None = None
    custom_fields: list[str] | None = None
    filter_id: int | None = None
    ids: list[int] | None = None
    owner_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    pipeline_id: int | None = None
    stage_id: int | None = None
    status: list[Literal["open", "won", "lost", "deleted"]] | None = None
    updated_since: str | None = None
    updated_until: str | None = None
    sort_by: Literal["id", "update_time", "add_time"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealListQuery(ArchivedDealListQuery):
    include_option_labels: bool | None = None
    include_labels: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealFilesQuery(OffsetQuery):
    sort: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealUpdatesQuery(OffsetQuery):
    all_changes: Literal["1"] | None = None
    items: list[str] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealMailMessagesQuery(OffsetQuery):
    include_body: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealSearchQuery(CursorQuery):
    fields: list[Literal["custom_fields", "notes", "title"]] | None = None
    exact_match: bool | None = None
    person_id: int | None = None
    organization_id: int | None = None
    status: Literal["open", "won", "lost"] | None = None
    include_fields: list[Literal["deal.cc_email"]] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealSummaryQuery(ModelBase):
    status: Literal["open", "won", "lost"] | None = None
    filter_id: int | None = None
    user_id: int | None = None
    pipeline_id: int | None = None
    stage_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealTimelineQuery(ModelBase):
    start_date: str
    interval: Literal["day", "week", "month", "quarter"]
    amount: int
    field_key: str
    user_id: int | None = None
    pipeline_id: int | None = None
    filter_id: int | None = None
    exclude_deals: Literal[0, 1] | None = None
    totals_convert_currency: str | None = None
