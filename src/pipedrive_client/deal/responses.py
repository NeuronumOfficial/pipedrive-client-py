from typing import Any, Generic, Literal, TypeVar, get_args

import attr
import cattr

from pipedrive_client.base_schema import ModelBase
from pipedrive_client.deal.schemas import Deal

T = TypeVar("T")


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Pagination(ModelBase):
    next_cursor: str | None = None
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None
    next_start: int | None = None
    pagination: "Pagination | None" = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ContactValue(ModelBase):
    value: str
    label: str | None = None
    primary: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class User(ModelBase):
    id: int | None = None
    name: str | None = None
    email: str | None = None
    has_pic: int | None = None
    pic_hash: str | None = None
    active_flag: bool | None = None
    value: int | None = None
    default_currency: str | None = None
    locale: str | None = None
    lang: int | None = None
    phone: str | None = None
    activated: bool | None = None
    last_login: str | None = None
    created: str | None = None
    modified: str | None = None
    has_created_company: bool | None = None
    access: list[dict[str, str | bool]] | None = None
    timezone_name: str | None = None
    timezone_offset: str | None = None
    role_id: int | None = None
    icon_url: str | None = None
    is_you: bool | None = None
    is_deleted: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Picture(ModelBase):
    id: int
    item_type: str | None = None
    item_id: int | None = None
    active_flag: bool | None = None
    add_time: str | None = None
    update_time: str | None = None
    added_by_user_id: int | None = None
    pictures: dict[str, str] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Organization(ModelBase):
    id: int | None = None
    name: str | None = None
    people_count: int | None = None
    owner_id: int | None = None
    address: str | None = None
    cc_email: str | None = None
    label_ids: list[int] | None = None
    value: int | None = None
    active_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Person(ModelBase):
    id: int | None = None
    name: str | None = None
    active_flag: bool | None = None
    email: list[ContactValue] | None = None
    phone: list[ContactValue] | None = None
    owner_id: int | User | None = None
    company_id: int | None = None
    value: int | None = None
    org_id: Organization | None = None
    first_name: str | None = None
    last_name: str | None = None
    first_char: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    visible_to: str | None = None
    picture_id: Picture | None = None
    label: int | None = None
    label_ids: list[int] | None = None
    org_name: str | None = None
    owner_name: str | None = None
    cc_email: str | None = None
    email_messages_count: int | None = None
    activities_count: int | None = None
    done_activities_count: int | None = None
    undone_activities_count: int | None = None
    files_count: int | None = None
    notes_count: int | None = None
    followers_count: int | None = None
    last_incoming_mail_time: str | None = None
    last_outgoing_mail_time: str | None = None
    open_deals_count: int | None = None
    related_open_deals_count: int | None = None
    closed_deals_count: int | None = None
    related_closed_deals_count: int | None = None
    won_deals_count: int | None = None
    related_won_deals_count: int | None = None
    lost_deals_count: int | None = None
    related_lost_deals_count: int | None = None
    next_activity_date: str | None = None
    next_activity_time: str | None = None
    next_activity_id: int | None = None
    last_activity_id: int | None = None
    last_activity_date: str | None = None
    marketing_status: str | None = None
    participant_open_deals_count: int | None = None
    participant_closed_deals_count: int | None = None
    sync_needed: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LegacyDeal(ModelBase):
    id: int
    title: str
    creator_user_id: int | None = None
    user_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    stage_id: int | None = None
    value: float | None = None
    currency: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    stage_change_time: str | None = None
    active: bool | None = None
    deleted: bool | None = None
    is_archived: bool | None = None
    archive_time: str | None = None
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
    merge_what_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedObjects(ModelBase):
    deal: dict[str, LegacyDeal] | None = None
    user: dict[str, User] | None = None
    organization: dict[str, Organization] | None = None
    person: dict[str, Person] | None = None
    all_of: "tuple[RelatedObjects, ...] | None" = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ApiResponse(ModelBase, Generic[T]):
    success: bool
    data: T
    additional_data: Pagination | None = None
    related_objects: RelatedObjects | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FieldChange(ModelBase):
    field_key: str
    old_value: Any = None
    new_value: Any = None
    actor_user_id: int | None = None
    time: str | None = None
    change_source: str | None = None
    change_source_user_agent: str | None = None
    is_bulk_update_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Conversion(ModelBase):
    conversion_id: str
    status: Literal["not_started", "running", "completed", "failed", "rejected"] | None = None
    lead_id: str | None = None
    deal_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Discount(ModelBase):
    id: str
    type: Literal["percentage", "amount"] | None = None
    amount: float | None = None
    description: str | None = None
    deal_id: int | None = None
    created_at: str | None = None
    created_by: int | None = None
    updated_at: str | None = None
    updated_by: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealFile(ModelBase):
    id: int
    user_id: int | None = None
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    product_id: int | None = None
    activity_id: int | None = None
    lead_id: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    file_name: str | None = None
    file_size: int | None = None
    active_flag: bool | None = None
    inline_flag: bool | None = None
    remote_location: str | None = None
    remote_id: str | None = None
    cid: str | None = None
    s3_bucket: str | None = None
    mail_message_id: str | None = None
    mail_template_id: str | None = None
    deal_name: str | None = None
    person_name: str | None = None
    org_name: str | None = None
    product_name: str | None = None
    lead_name: str | None = None
    url: str | None = None
    name: str | None = None
    description: str | None = None
    project_id: int | None = None
    log_id: int | None = None
    file_type: str | None = None
    people_name: str | None = None
    project_name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealUpdate(ModelBase):
    object: str
    timestamp: str
    data: dict[str, Any]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Follower(ModelBase):
    user_id: int
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FollowerChange(ModelBase):
    action: str
    actor_user_id: int | None = None
    follower_user_id: int | None = None
    time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailParty(ModelBase):
    id: int | None = None
    email_address: str | None = None
    name: str | None = None
    linked_person_id: int | None = None
    linked_person_name: str | None = None
    mail_message_party_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailMessage(ModelBase):
    id: int
    from_: list[MailParty] | None = None
    to: list[MailParty] | None = None
    cc: list[MailParty] | None = None
    bcc: list[MailParty] | None = None
    body_url: str | None = None
    body: str | None = None
    account_id: str | None = None
    user_id: int | None = None
    mail_thread_id: int | None = None
    subject: str | None = None
    snippet: str | None = None
    mail_tracking_status: str | None = None
    mail_link_tracking_enabled_flag: bool | None = None
    read_flag: bool | None = None
    draft: str | None = None
    draft_flag: bool | None = None
    synced_flag: bool | None = None
    deleted_flag: bool | None = None
    has_body_flag: bool | None = None
    sent_flag: bool | None = None
    sent_from_pipedrive_flag: bool | None = None
    smart_bcc_flag: bool | None = None
    message_time: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    has_attachments_flag: bool | None = None
    has_inline_attachments_flag: bool | None = None
    has_real_attachments_flag: bool | None = None
    nylas_id: str | None = None
    s3_bucket: str | None = None
    s3_bucket_path: str | None = None
    external_deleted_flag: bool | None = None
    mua_message_id: str | None = None
    template_id: int | None = None
    timestamp: str | None = None
    item_type: str | None = None
    company_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailMessageUpdate(ModelBase):
    object: str
    timestamp: str
    data: MailMessage


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ParticipantDeal(ModelBase):
    deal_id: int
    title: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Participant(ModelBase):
    id: int
    person_id: Person | None = None
    add_time: str | None = None
    active_flag: bool | None = None
    related_item_data: ParticipantDeal | None = None
    person: Person | None = None
    added_by_user_id: User | None = None
    related_item_type: str | None = None
    related_item_id: int | None = None
    marketing_status: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ParticipantChange(ModelBase):
    action: str
    actor_user_id: int | None = None
    person_id: int | None = None
    time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchReference(ModelBase):
    id: int
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchDeal(ModelBase):
    id: int
    type: str | None = None
    title: str | None = None
    value: float | None = None
    currency: str | None = None
    status: str | None = None
    visible_to: int | None = None
    owner: SearchReference | None = None
    stage: SearchReference | None = None
    person: SearchReference | None = None
    organization: SearchReference | None = None
    custom_fields: list[Any] | None = None
    notes: list[str] | None = None
    is_archived: bool | None = None
    cc_email: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchResult(ModelBase):
    item: SearchDeal
    result_score: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchResults(ModelBase):
    items: tuple[SearchResult, ...]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class CurrencyTotal(ModelBase):
    value: float | None = None
    count: int | None = None
    value_converted: float | None = None
    value_formatted: str | None = None
    value_converted_formatted: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealSummary(ModelBase):
    values_total: dict[str, CurrencyTotal] | None = None
    weighted_values_total: dict[str, CurrencyTotal] | None = None
    total_count: int | None = None
    total_currency_converted_value: float | None = None
    total_weighted_currency_converted_value: float | None = None
    total_currency_converted_value_formatted: str | None = None
    total_weighted_currency_converted_value_formatted: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class TimelineTotals(ModelBase):
    count: int | None = None
    values: dict[str, float] | None = None
    weighted_values: dict[str, float] | None = None
    open_count: int | None = None
    open_values: dict[str, float] | None = None
    weighted_open_values: dict[str, float] | None = None
    won_count: int | None = None
    won_values: dict[str, float] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class TimelinePeriod(ModelBase):
    period_start: str
    period_end: str
    deals: tuple[LegacyDeal, ...] | None = None
    totals: TimelineTotals | None = None
    totals_converted: TimelineTotals | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletedItem(ModelBase):
    id: int | str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletedFollower(ModelBase):
    user_id: int


converter = cattr.Converter()


def _structure_user_id(value: Any, _: Any) -> int | User | None:
    if value is None or type(value) is int:
        return value
    if isinstance(value, dict):
        return converter.structure(value, User)
    raise TypeError("Expected an integer user ID or a user object")


def _structure_scalar(value: Any, union_type: Any) -> Any:
    if type(value) not in get_args(union_type):
        raise TypeError(f"Expected {union_type}, got {type(value).__name__}")
    return value


converter.register_structure_hook(
    int | User | None, _structure_user_id
)
converter.register_structure_hook(int | str, _structure_scalar)
converter.register_structure_hook(str | bool, _structure_scalar)
converter.register_structure_hook(
    MailMessage,
    cattr.gen.make_dict_structure_fn(
        MailMessage, converter, from_=cattr.gen.override(rename="from")
    ),
)
converter.register_structure_hook(
    RelatedObjects,
    cattr.gen.make_dict_structure_fn(
        RelatedObjects, converter, all_of=cattr.gen.override(rename="allOf")
    ),
)

DealsResponse = ApiResponse[tuple[Deal, ...]]
