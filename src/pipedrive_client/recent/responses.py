from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseDataItemDataDeal(ModelBase):
    title: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseDataItemDataOrganization(ModelBase):
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseDataItemDataUser(ModelBase):
    email: str | None = None
    icon_url: str | None = None
    is_you: bool | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UserAccess(ModelBase):
    app: str | None = None
    admin: bool | None = None
    permission_set_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseDataItemData(ModelBase):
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
    filter_code: str | None = None
    is_editable: bool | None = None
    type: str | None = None
    temporary_flag: bool | None = None
    visible_to: int | None = None
    last_used_time: str | None = None
    custom_view_id: int | None = None
    content: str | None = None
    deal: GetRecentsResponseDataItemDataDeal | None = None
    last_update_user_id: int | None = None
    organization: GetRecentsResponseDataItemDataOrganization | None = None
    person: GetRecentsResponseDataItemDataOrganization | None = None
    project_id: int | None = None
    project: GetRecentsResponseDataItemDataDeal | None = None
    task_id: int | None = None
    task: GetRecentsResponseDataItemDataDeal | None = None
    pinned_to_deal_flag: bool | None = None
    pinned_to_organization_flag: bool | None = None
    pinned_to_person_flag: bool | None = None
    pinned_to_project_flag: bool | None = None
    pinned_to_task_flag: bool | None = None
    user: GetRecentsResponseDataItemDataUser | None = None
    url_title: str | None = None
    order_nr: int | None = None
    active: bool | None = None
    deal_probability: int | None = None
    code: str | None = None
    unit: str | None = None
    tax: float | None = None
    category: str | None = None
    selectable: bool | None = None
    first_char: str | None = None
    owner_id: int | None = None
    files_count: int | None = None
    prices: tuple[dict[str, Any], ...] | None = None
    pipeline_id: int | None = None
    rotten_flag: bool | None = None
    rotten_days: int | None = None
    default_currency: str | None = None
    locale: str | None = None
    lang: int | None = None
    email: str | None = None
    phone: str | None = None
    activated: bool | None = None
    last_login: str | None = None
    created: str | None = None
    modified: str | None = None
    has_created_company: bool | None = None
    access: tuple[UserAccess, ...] | None = None
    timezone_name: str | None = None
    timezone_offset: str | None = None
    role_id: int | None = None
    icon_url: str | None = None
    is_you: bool | None = None
    is_deleted: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseDataItem(ModelBase):
    item: str | None = None
    id: int | None = None
    data: GetRecentsResponseDataItemData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseAdditionalDataPagination(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponseAdditionalData(ModelBase):
    since_timestamp: str | None = None
    last_timestamp_on_page: str | None = None
    pagination: GetRecentsResponseAdditionalDataPagination | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetRecentsResponseDataItem, ...] | None = None
    additional_data: GetRecentsResponseAdditionalData | None = None
