from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase, register_renames


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationChangelogResponseDataItem(ModelBase):
    field_key: str | None = None
    old_value: str | None = None
    new_value: str | None = None
    actor_user_id: int | None = None
    time: str | None = None
    change_source: str | None = None
    change_source_user_agent: str | None = None
    is_bulk_update_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationChangelogResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationChangelogResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationChangelogResponseDataItem, ...] | None = None
    additional_data: GetOrganizationChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFilesResponseDataItem(ModelBase):
    id: int | None = None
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


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFilesResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFilesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationFilesResponseDataItem, ...] | None = None
    additional_data: GetOrganizationFilesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationUpdatesResponseDataItem(ModelBase):
    object: str | None = None
    timestamp: str | None = None
    data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationDataWithId(ModelBase):
    id: int | None = None
    name: str | None = None
    people_count: int | None = None
    owner_id: int | None = None
    address: str | None = None
    cc_email: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedOrganizationData(ModelBase):
    ORGANIZATION_ID: OrganizationDataWithId | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UserDataWithId(ModelBase):
    id: int | None = None
    name: str | None = None
    email: str | None = None
    has_pic: int | None = None
    pic_hash: str | None = None
    active_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationUpdatesResponseRelatedObjectsUser(ModelBase):
    USER_ID: UserDataWithId | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationUpdatesResponseRelatedObjects(ModelBase):
    organization: RelatedOrganizationData | None = None
    user: GetOrganizationUpdatesResponseRelatedObjectsUser | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationUpdatesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationUpdatesResponseDataItem, ...] | None = None
    additional_data: GetOrganizationFilesResponseAdditionalData | None = None
    related_objects: GetOrganizationUpdatesResponseRelatedObjects | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailMessageItemForListFromItem(ModelBase):
    id: int | None = None
    email_address: str | None = None
    name: str | None = None
    linked_person_id: int | None = None
    linked_person_name: str | None = None
    mail_message_party_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailMessageItemForList(ModelBase):
    id: int | None = None
    from_: tuple[MailMessageItemForListFromItem, ...] | None = None
    to: tuple[MailMessageItemForListFromItem, ...] | None = None
    cc: tuple[MailMessageItemForListFromItem, ...] | None = None
    bcc: tuple[MailMessageItemForListFromItem, ...] | None = None
    body_url: str | None = None
    body: str | None = None
    account_id: str | None = None
    user_id: int | None = None
    mail_thread_id: int | None = None
    subject: str | None = None
    snippet: str | None = None
    mail_tracking_status: str | None = None
    mail_link_tracking_enabled_flag: float | None = None
    read_flag: float | None = None
    draft: str | None = None
    draft_flag: float | None = None
    synced_flag: float | None = None
    deleted_flag: float | None = None
    has_body_flag: float | None = None
    sent_flag: float | None = None
    sent_from_pipedrive_flag: float | None = None
    smart_bcc_flag: float | None = None
    message_time: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    has_attachments_flag: float | None = None
    has_inline_attachments_flag: float | None = None
    has_real_attachments_flag: float | None = None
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
class GetOrganizationMailMessagesResponseDataItem(ModelBase):
    object: str | None = None
    timestamp: str | None = None
    data: MailMessageItemForList | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationMailMessagesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationMailMessagesResponseDataItem, ...] | None = None
    additional_data: GetOrganizationFilesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergeOrganizationsResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergeOrganizationsResponse(ModelBase):
    success: bool | None = None
    data: MergeOrganizationsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[float, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationItemAddress(ModelBase):
    value: str | None = None
    country: str | None = None
    admin_area_level_1: str | None = None
    admin_area_level_2: str | None = None
    locality: str | None = None
    sublocality: str | None = None
    route: str | None = None
    street_number: str | None = None
    subpremise: str | None = None
    postal_code: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationsResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    owner_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    is_deleted: bool | None = None
    visible_to: int | None = None
    address: OrganizationItemAddress | None = None
    label_ids: tuple[int, ...] | None = None
    website: str | None = None
    linkedin: str | None = None
    industry: int | None = None
    annual_revenue: int | None = None
    employee_count: int | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationsResponseDataItem, ...] | None = None
    additional_data: GetOrganizationChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationResponse(ModelBase):
    success: bool | None = None
    data: GetOrganizationsResponseDataItem | None = None


DeleteOrganizationResponse = MergeOrganizationsResponse


GetOrganizationResponse = AddOrganizationResponse


UpdateOrganizationResponse = AddOrganizationResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFollowersResponseDataItem(ModelBase):
    user_id: int | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFollowersResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetOrganizationFollowersResponseDataItem, ...] | None = None
    additional_data: GetOrganizationChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFollowerResponse(ModelBase):
    success: bool | None = None
    data: GetOrganizationFollowersResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FollowerChangelogItem(ModelBase):
    action: str | None = None
    actor_user_id: int | None = None
    follower_user_id: int | None = None
    time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFollowersChangelogResponse(ModelBase):
    success: bool | None = None
    data: tuple[FollowerChangelogItem, ...] | None = None
    additional_data: GetOrganizationChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFollowerResponseData(ModelBase):
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFollowerResponse(ModelBase):
    success: bool | None = None
    data: DeleteOrganizationFollowerResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchOrganizationResponseDataItemsItemItem(ModelBase):
    id: int | None = None
    type: str | None = None
    name: str | None = None
    address: str | None = None
    visible_to: int | None = None
    owner: MergeOrganizationsResponseData | None = None
    custom_fields: tuple[str, ...] | None = None
    notes: tuple[str, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchOrganizationResponseDataItemsItem(ModelBase):
    result_score: float | None = None
    item: SearchOrganizationResponseDataItemsItemItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchOrganizationResponseData(ModelBase):
    items: tuple[SearchOrganizationResponseDataItemsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchOrganizationResponse(ModelBase):
    success: bool | None = None
    data: SearchOrganizationResponseData | None = None
    additional_data: GetOrganizationChangelogResponseAdditionalData | None = None


register_renames(MailMessageItemForList, from_="from")
