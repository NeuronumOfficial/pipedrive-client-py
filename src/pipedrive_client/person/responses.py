from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase, register_renames


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonChangelogResponseDataItem(ModelBase):
    field_key: str | None = None
    old_value: str | None = None
    new_value: str | None = None
    actor_user_id: int | None = None
    time: str | None = None
    change_source: str | None = None
    change_source_user_agent: str | None = None
    is_bulk_update_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonChangelogResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonChangelogResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonChangelogResponseDataItem, ...] | None = None
    additional_data: GetPersonChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFilesResponseDataItem(ModelBase):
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
class GetPersonFilesResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFilesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonFilesResponseDataItem, ...] | None = None
    additional_data: GetPersonFilesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonUpdatesResponseDataItem(ModelBase):
    object: str | None = None
    timestamp: str | None = None
    data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedDealDataDEALID(ModelBase):
    id: int | None = None
    title: str | None = None
    status: str | None = None
    value: float | None = None
    currency: str | None = None
    stage_id: int | None = None
    pipeline_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedDealData(ModelBase):
    DEAL_ID: RelatedDealDataDEALID | None = None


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
class GetPersonUpdatesResponseRelatedObjectsUser(ModelBase):
    USER_ID: UserDataWithId | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PersonDataWithActiveFlagEmailItem(ModelBase):
    label: str | None = None
    value: str | None = None
    primary: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PersonDataWithActiveFlag(ModelBase):
    active_flag: bool | None = None
    id: int | None = None
    name: str | None = None
    email: tuple[PersonDataWithActiveFlagEmailItem, ...] | None = None
    phone: tuple[PersonDataWithActiveFlagEmailItem, ...] | None = None
    owner_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonUpdatesResponseRelatedObjectsPerson(ModelBase):
    PERSON_ID: PersonDataWithActiveFlag | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonUpdatesResponseRelatedObjects(ModelBase):
    deal: RelatedDealData | None = None
    organization: RelatedOrganizationData | None = None
    user: GetPersonUpdatesResponseRelatedObjectsUser | None = None
    person: GetPersonUpdatesResponseRelatedObjectsPerson | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonUpdatesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonUpdatesResponseDataItem, ...] | None = None
    additional_data: GetPersonFilesResponseAdditionalData | None = None
    related_objects: GetPersonUpdatesResponseRelatedObjects | None = None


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
class GetPersonMailMessagesResponseDataItem(ModelBase):
    object: str | None = None
    timestamp: str | None = None
    data: MailMessageItemForList | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonMailMessagesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonMailMessagesResponseDataItem, ...] | None = None
    additional_data: GetPersonFilesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergePersonItemPhoneItem(ModelBase):
    value: str | None = None
    primary: bool | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PictureDataWithIDPictures(ModelBase):
    field_128: str | None = None
    field_512: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PictureDataWithID(ModelBase):
    id: int | None = None
    item_type: str | None = None
    item_id: int | None = None
    active_flag: bool | None = None
    add_time: str | None = None
    update_time: str | None = None
    added_by_user_id: int | None = None
    pictures: PictureDataWithIDPictures | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergePersonItem(ModelBase):
    id: int | None = None
    company_id: int | None = None
    active_flag: bool | None = None
    phone: tuple[MergePersonItemPhoneItem, ...] | None = None
    email: tuple[MergePersonItemPhoneItem, ...] | None = None
    first_char: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    visible_to: str | None = None
    picture_id: PictureDataWithID | None = None
    label: int | None = None
    label_ids: tuple[int, ...] | None = None
    org_name: str | None = None
    owner_name: str | None = None
    cc_email: str | None = None
    owner_id: int | None = None
    org_id: int | None = None
    merge_what_id: int | None = None
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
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
    participant_open_deals_count: int | None = None
    participant_closed_deals_count: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergePersonsResponse(ModelBase):
    success: bool | None = None
    data: MergePersonItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[float, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonPictureResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonPictureResponse(ModelBase):
    success: bool | None = None
    data: DeletePersonPictureResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedPictureData(ModelBase):
    PICTURE_ID: PictureDataWithID | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonPictureResponse(ModelBase):
    success: bool | None = None
    data: RelatedPictureData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponseDataItemDEALIDDeal(ModelBase):
    id: int | None = None
    company_id: int | None = None
    creator_user_id: int | None = None
    user_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    stage_id: int | None = None
    title: str | None = None
    value: float | None = None
    currency: str | None = None
    add_time: str | None = None
    first_add_time: str | None = None
    update_time: str | None = None
    stage_change_time: str | None = None
    active: bool | None = None
    deleted: bool | None = None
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


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponseDataItemDEALIDProduct(ModelBase):
    id: int | None = None
    company_id: int | None = None
    name: str | None = None
    code: str | None = None
    description: str | None = None
    unit: str | None = None
    tax: float | None = None
    category: str | None = None
    active_flag: bool | None = None
    selectable: bool | None = None
    first_char: str | None = None
    visible_to: str | None = None
    owner_id: int | None = None
    files_count: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    deal_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponseDataItemDEALID(ModelBase):
    deal: GetPersonProductsResponseDataItemDEALIDDeal | None = None
    product: GetPersonProductsResponseDataItemDEALIDProduct | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponseDataItem(ModelBase):
    DEAL_ID: GetPersonProductsResponseDataItemDEALID | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponseAdditionalDataPagination(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None
    next_start: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponseAdditionalData(ModelBase):
    pagination: GetPersonProductsResponseAdditionalDataPagination | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonProductsResponseDataItem, ...] | None = None
    additional_data: GetPersonProductsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PersonItemAddress(ModelBase):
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
class GetPersonsResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    owner_id: int | None = None
    org_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    emails: tuple[MergePersonItemPhoneItem, ...] | None = None
    phones: tuple[MergePersonItemPhoneItem, ...] | None = None
    is_deleted: bool | None = None
    visible_to: int | None = None
    label_ids: tuple[int, ...] | None = None
    picture_id: int | None = None
    postal_address: PersonItemAddress | None = None
    notes: str | None = None
    im: tuple[MergePersonItemPhoneItem, ...] | None = None
    birthday: str | None = None
    job_title: str | None = None
    track_open: str | None = None
    track_click: str | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonsResponseDataItem, ...] | None = None
    additional_data: GetPersonChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonResponse(ModelBase):
    success: bool | None = None
    data: GetPersonsResponseDataItem | None = None


DeletePersonResponse = DeletePersonPictureResponse


GetPersonResponse = AddPersonResponse


UpdatePersonResponse = AddPersonResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFollowersResponseDataItem(ModelBase):
    user_id: int | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFollowersResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPersonFollowersResponseDataItem, ...] | None = None
    additional_data: GetPersonChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFollowerResponse(ModelBase):
    success: bool | None = None
    data: GetPersonFollowersResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FollowerChangelogItem(ModelBase):
    action: str | None = None
    actor_user_id: int | None = None
    follower_user_id: int | None = None
    time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFollowersChangelogResponse(ModelBase):
    success: bool | None = None
    data: tuple[FollowerChangelogItem, ...] | None = None
    additional_data: GetPersonChangelogResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFollowerResponseData(ModelBase):
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFollowerResponse(ModelBase):
    success: bool | None = None
    data: DeletePersonFollowerResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonPictureResponseData(ModelBase):
    id: int | None = None
    item_type: str | None = None
    item_id: int | None = None
    added_by_user_id: int | None = None
    active_flag: bool | None = None
    file_size: int | None = None
    pictures: PictureDataWithIDPictures | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonPictureResponse(ModelBase):
    success: bool | None = None
    data: GetPersonPictureResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchPersonsResponseDataItemsItemItemOrganization(ModelBase):
    id: int | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchPersonsResponseDataItemsItemItem(ModelBase):
    id: int | None = None
    type: str | None = None
    name: str | None = None
    phones: tuple[str, ...] | None = None
    emails: tuple[str, ...] | None = None
    visible_to: int | None = None
    owner: DeletePersonPictureResponseData | None = None
    organization: SearchPersonsResponseDataItemsItemItemOrganization | None = None
    custom_fields: tuple[str, ...] | None = None
    notes: tuple[str, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchPersonsResponseDataItemsItem(ModelBase):
    result_score: float | None = None
    item: SearchPersonsResponseDataItemsItemItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchPersonsResponseData(ModelBase):
    items: tuple[SearchPersonsResponseDataItemsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchPersonsResponse(ModelBase):
    success: bool | None = None
    data: SearchPersonsResponseData | None = None
    additional_data: GetPersonChangelogResponseAdditionalData | None = None


register_renames(MailMessageItemForList, from_="from")
register_renames(PictureDataWithIDPictures, field_128="128", field_512="512")
