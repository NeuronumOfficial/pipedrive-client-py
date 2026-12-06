import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineConversionStatisticsResponseDataStageConversionsItem(ModelBase):
    from_stage_id: int | None = None
    to_stage_id: int | None = None
    conversion_rate: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineConversionStatisticsResponseData(ModelBase):
    stage_conversions: (
        tuple[GetPipelineConversionStatisticsResponseDataStageConversionsItem, ...] | None
    ) = None
    won_conversion: int | None = None
    lost_conversion: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineConversionStatisticsResponse(ModelBase):
    success: bool | None = None
    data: GetPipelineConversionStatisticsResponseData | None = None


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
class GetPipelineDealsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineDealsResponse(ModelBase):
    success: bool | None = None
    data: tuple[DealStrict, ...] | None = None
    additional_data: GetPipelineDealsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseDataMovementsBetweenStages(ModelBase):
    count: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseDataNewDealsValues(ModelBase):
    CURRENCY_ID: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseDataNewDealsFormattedValues(ModelBase):
    CURRENCY_ID: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseDataNewDeals(ModelBase):
    count: int | None = None
    deals_ids: tuple[int, ...] | None = None
    values: GetPipelineMovementStatisticsResponseDataNewDealsValues | None = None
    formatted_values: (
        GetPipelineMovementStatisticsResponseDataNewDealsFormattedValues | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseDataAverageAgeInDaysByStagesItem(ModelBase):
    stage_id: int | None = None
    value: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseDataAverageAgeInDays(ModelBase):
    across_all_stages: int | None = None
    by_stages: (
        tuple[GetPipelineMovementStatisticsResponseDataAverageAgeInDaysByStagesItem, ...] | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponseData(ModelBase):
    movements_between_stages: (
        GetPipelineMovementStatisticsResponseDataMovementsBetweenStages | None
    ) = None
    new_deals: GetPipelineMovementStatisticsResponseDataNewDeals | None = None
    deals_left_open: GetPipelineMovementStatisticsResponseDataNewDeals | None = None
    won_deals: GetPipelineMovementStatisticsResponseDataNewDeals | None = None
    lost_deals: GetPipelineMovementStatisticsResponseDataNewDeals | None = None
    average_age_in_days: GetPipelineMovementStatisticsResponseDataAverageAgeInDays | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineMovementStatisticsResponse(ModelBase):
    success: bool | None = None
    data: GetPipelineMovementStatisticsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelinesResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    order_nr: int | None = None
    is_deleted: bool | None = None
    is_deal_probability_enabled: bool | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelinesResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelinesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPipelinesResponseDataItem, ...] | None = None
    additional_data: GetPipelinesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPipelineResponse(ModelBase):
    success: bool | None = None
    data: GetPipelinesResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePipelineResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePipelineResponse(ModelBase):
    success: bool | None = None
    data: DeletePipelineResponseData | None = None


GetPipelineResponse = AddPipelineResponse


UpdatePipelineResponse = AddPipelineResponse
