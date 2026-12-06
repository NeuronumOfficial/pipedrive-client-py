from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealCreatorUserId(ModelBase):
    id: int | None = None
    name: str | None = None
    email: str | None = None
    has_pic: int | None = None
    pic_hash: str | None = None
    active_flag: bool | None = None
    value: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealUserDataWithId(ModelBase):
    id: int | None = None
    name: str | None = None
    email: str | None = None
    has_pic: bool | None = None
    pic_hash: str | None = None
    active_flag: bool | None = None
    value: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealPersonDataWithIdEmailItem(ModelBase):
    label: str | None = None
    value: str | None = None
    primary: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealPersonDataWithId(ModelBase):
    active_flag: bool | None = None
    name: str | None = None
    email: tuple[DealPersonDataWithIdEmailItem, ...] | None = None
    phone: tuple[DealPersonDataWithIdEmailItem, ...] | None = None
    owner_id: int | None = None
    value: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DealOrganizationDataWithId(ModelBase):
    name: str | None = None
    people_count: int | None = None
    owner_id: int | None = None
    address: str | None = None
    active_flag: bool | None = None
    cc_email: str | None = None
    value: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Deal(ModelBase):
    id: int | None = None
    creator_user_id: DealCreatorUserId | None = None
    user_id: DealUserDataWithId | None = None
    person_id: DealPersonDataWithId | None = None
    org_id: DealOrganizationDataWithId | None = None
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
class GetProductDealsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationDataWithIdAndActiveFlag(ModelBase):
    active_flag: bool | None = None
    id: int | None = None
    name: str | None = None
    people_count: int | None = None
    owner_id: int | None = None
    address: str | None = None
    cc_email: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedOrganizationDataWithActiveFlag(ModelBase):
    ORGANIZATION_ID: OrganizationDataWithIdAndActiveFlag | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PersonDataWithActiveFlag(ModelBase):
    active_flag: bool | None = None
    id: int | None = None
    name: str | None = None
    email: tuple[DealPersonDataWithIdEmailItem, ...] | None = None
    phone: tuple[DealPersonDataWithIdEmailItem, ...] | None = None
    owner_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductDealsResponseRelatedObjectsPerson(ModelBase):
    PERSON_ID: PersonDataWithActiveFlag | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UserDataWithId(ModelBase):
    id: int | None = None
    name: str | None = None
    email: str | None = None
    has_pic: int | None = None
    pic_hash: str | None = None
    active_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductDealsResponseRelatedObjectsUser(ModelBase):
    USER_ID: UserDataWithId | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class BaseStage(ModelBase):
    id: int | None = None
    order_nr: int | None = None
    name: str | None = None
    active_flag: bool | None = None
    deal_probability: int | None = None
    pipeline_id: int | None = None
    rotten_flag: bool | None = None
    rotten_days: int | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class BasePipeline(ModelBase):
    id: int | None = None
    name: str | None = None
    url_title: str | None = None
    order_nr: int | None = None
    active: bool | None = None
    deal_probability: bool | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductDealsResponseRelatedObjects(ModelBase):
    organization: RelatedOrganizationDataWithActiveFlag | None = None
    person: GetProductDealsResponseRelatedObjectsPerson | None = None
    user: GetProductDealsResponseRelatedObjectsUser | None = None
    stage: BaseStage | None = None
    pipeline: BasePipeline | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductDealsResponse(ModelBase):
    success: bool | None = None
    data: tuple[Deal, ...] | None = None
    additional_data: GetProductDealsResponseAdditionalData | None = None
    related_objects: GetProductDealsResponseRelatedObjects | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFilesResponseDataItem(ModelBase):
    id: int | None = None
    product_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    file_name: str | None = None
    file_size: int | None = None
    active_flag: bool | None = None
    inline_flag: bool | None = None
    remote_location: str | None = None
    remote_id: str | None = None
    s3_bucket: str | None = None
    product_name: str | None = None
    url: str | None = None
    name: str | None = None
    description: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFilesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProductFilesResponseDataItem, ...] | None = None
    additional_data: GetProductDealsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ProductPrice(ModelBase):
    price: float | None = None
    cost: float | None = None
    product_id: int | None = None
    currency: str | None = None
    direct_cost: float | None = None
    notes: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductsResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    code: str | None = None
    unit: str | None = None
    tax: float | None = None
    is_deleted: bool | None = None
    is_linkable: bool | None = None
    visible_to: float | None = None
    owner_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    description: str | None = None
    category: str | None = None
    custom_fields: dict[str, Any] | None = None
    billing_frequency: str | None = None
    billing_frequency_cycles: int | None = None
    prices: tuple[ProductPrice, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProductsResponseDataItem, ...] | None = None
    additional_data: GetProductsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductResponse(ModelBase):
    success: bool | None = None
    data: GetProductsResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFollowersResponseDataItem(ModelBase):
    user_id: int | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFollowersResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProductFollowersResponseDataItem, ...] | None = None
    additional_data: GetProductsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFollowerResponse(ModelBase):
    success: bool | None = None
    data: GetProductFollowersResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FollowerChangelogItem(ModelBase):
    action: str | None = None
    actor_user_id: int | None = None
    follower_user_id: int | None = None
    time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFollowersChangelogResponse(ModelBase):
    success: bool | None = None
    data: tuple[FollowerChangelogItem, ...] | None = None
    additional_data: GetProductsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFollowerResponseData(ModelBase):
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFollowerResponse(ModelBase):
    success: bool | None = None
    data: DeleteProductFollowerResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProductsResponseDataItemsItemItemOwner(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProductsResponseDataItemsItemItem(ModelBase):
    id: int | None = None
    type: str | None = None
    name: str | None = None
    code: str | None = None
    visible_to: int | None = None
    owner: SearchProductsResponseDataItemsItemItemOwner | None = None
    custom_fields: tuple[str, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProductsResponseDataItemsItem(ModelBase):
    result_score: float | None = None
    item: SearchProductsResponseDataItemsItemItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProductsResponseData(ModelBase):
    items: tuple[SearchProductsResponseDataItemsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProductsResponse(ModelBase):
    success: bool | None = None
    data: SearchProductsResponseData | None = None
    additional_data: GetProductsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductResponse(ModelBase):
    success: bool | None = None
    data: SearchProductsResponseDataItemsItemItemOwner | None = None


GetProductResponse = AddProductResponse


UpdateProductResponse = AddProductResponse


DuplicateProductResponse = AddProductResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ProductVariationPrice(ModelBase):
    product_variation_id: int | None = None
    price: float | None = None
    cost: float | None = None
    currency: str | None = None
    direct_cost: float | None = None
    notes: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductVariationsResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    product_id: int | None = None
    prices: tuple[ProductVariationPrice, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductVariationsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProductVariationsResponseDataItem, ...] | None = None
    additional_data: GetProductsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductVariationResponse(ModelBase):
    success: bool | None = None
    data: GetProductVariationsResponseDataItem | None = None


UpdateProductVariationResponse = AddProductVariationResponse


DeleteProductVariationResponse = DeleteProductResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductImageResponseData(ModelBase):
    id: int | None = None
    product_id: int | None = None
    company_id: str | None = None
    public_url: str | None = None
    add_time: str | None = None
    mime_type: str | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductImageResponse(ModelBase):
    success: bool | None = None
    data: GetProductImageResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UploadProductImageResponseData(ModelBase):
    id: int | None = None
    product_id: int | None = None
    company_id: str | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UploadProductImageResponse(ModelBase):
    success: bool | None = None
    data: UploadProductImageResponseData | None = None


UpdateProductImageResponse = UploadProductImageResponse


DeleteProductImageResponse = DeleteProductResponse
