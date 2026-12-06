import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealStrict(ModelBase):
    id: int | None = None
    creator_user_id: int | None = None
    user_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    stage_id: int | None = None
    title: str | None = None
    value: float | None = None
    currency: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    stage_change_time: str | None = None
    active: bool | None = None
    deleted: bool | None = None
    is_archived: bool | None = None
    status: str | None = None
    probability: float | None = None
    next_activity_date: str | None = None
    next_activity_time: str | None = None
    next_activity_id: int | None = None
    last_activity_id: int | None = None
    last_activity_date: str | None = None
    lost_reason: str | None = None
    visible_to: str | None = None
    close_time: str | None = None
    pipeline_id: int | None = None
    won_time: str | None = None
    first_won_time: str | None = None
    lost_time: str | None = None
    products_count: int | None = None
    files_count: int | None = None
    notes_count: int | None = None
    followers_count: int | None = None
    email_messages_count: int | None = None
    activities_count: int | None = None
    done_activities_count: int | None = None
    undone_activities_count: int | None = None
    participants_count: int | None = None
    expected_close_date: str | None = None
    last_incoming_mail_time: str | None = None
    last_outgoing_mail_time: str | None = None
    label: str | None = None
    stage_order_nr: int | None = None
    person_name: str | None = None
    org_name: str | None = None
    next_activity_subject: str | None = None
    next_activity_type: str | None = None
    next_activity_duration: str | None = None
    next_activity_note: str | None = None
    formatted_value: str | None = None
    weighted_value: float | None = None
    formatted_weighted_value: str | None = None
    weighted_value_currency: str | None = None
    rotten_time: str | None = None
    owner_name: str | None = None
    cc_email: str | None = None
    org_hidden: bool | None = None
    person_hidden: bool | None = None
    origin: str | None = None
    origin_id: str | None = None
    channel: int | None = None
    channel_id: str | None = None
    arr: float | None = None
    mrr: float | None = None
    acv: float | None = None
    arr_currency: str | None = None
    mrr_currency: str | None = None
    acv_currency: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetStageDealsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetStageDealsResponse(ModelBase):
    success: bool | None = None
    data: tuple[DealStrict, ...] | None = None
    additional_data: GetStageDealsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class StageItem(ModelBase):
    id: int | None = None
    order_nr: int | None = None
    name: str | None = None
    is_deleted: bool | None = None
    deal_probability: int | None = None
    pipeline_id: int | None = None
    is_deal_rot_enabled: bool | None = None
    days_to_rotten: int | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetStagesResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetStagesResponse(ModelBase):
    success: bool | None = None
    data: tuple[StageItem, ...] | None = None
    additional_data: GetStagesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddStageResponse(ModelBase):
    success: bool | None = None
    data: StageItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteStageResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteStageResponse(ModelBase):
    success: bool | None = None
    data: DeleteStageResponseData | None = None


GetStageResponse = AddStageResponse


UpdateStageResponse = AddStageResponse
