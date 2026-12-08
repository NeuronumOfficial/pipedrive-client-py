from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetField(ModelBase):
    id: int | None = None
    key: str | None = None
    name: str | None = None
    order_nr: int | None = None
    field_type: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    last_updated_by_user_id: int | None = None
    created_by_user_id: int | None = None
    active_flag: bool | None = None
    edit_flag: bool | None = None
    index_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    add_visible_flag: bool | None = None
    important_flag: bool | None = None
    bulk_edit_allowed: bool | None = None
    searchable_flag: bool | None = None
    filtering_allowed: bool | None = None
    sortable_flag: bool | None = None
    mandatory_flag: bool | None = None
    options: tuple[dict[str, Any], ...] | None = None
    options_deleted: tuple[dict[str, Any], ...] | None = None
    is_subfield: bool | None = None
    subfields: tuple[dict[str, Any], ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadFieldsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetField, ...] | None = None
    additional_data: GetLeadFieldsResponseAdditionalData | None = None
