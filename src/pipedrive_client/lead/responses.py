from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadValue(ModelBase):
    amount: float | None = None
    currency: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Lead(ModelBase):
    id: str | None = None
    title: str | None = None
    owner_id: int | None = None
    creator_id: int | None = None
    label_ids: tuple[str, ...] | None = None
    person_id: int | None = None
    organization_id: int | None = None
    source_name: str | None = None
    origin: str | None = None
    origin_id: str | None = None
    channel: int | None = None
    channel_id: str | None = None
    source_deal_id: int | None = None
    is_archived: bool | None = None
    archive_reason: str | None = None
    was_seen: bool | None = None
    value: LeadValue | None = None
    expected_close_date: str | None = None
    next_activity_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    visible_to: str | None = None
    cc_email: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadsResponse(ModelBase):
    success: bool | None = None
    data: tuple[Lead, ...] | None = None
    additional_data: GetLeadsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddLeadResponse(ModelBase):
    success: bool | None = None
    data: Lead | None = None


GetArchivedLeadsResponse = GetLeadsResponse


GetLeadResponse = AddLeadResponse


UpdateLeadResponse = AddLeadResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteLeadResponseData(ModelBase):
    id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteLeadResponse(ModelBase):
    success: bool | None = None
    data: DeleteLeadResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadSearchItemItemOwner(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadSearchItemItemPerson(ModelBase):
    id: int | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadSearchItemItem(ModelBase):
    id: str | None = None
    type: str | None = None
    title: str | None = None
    owner: LeadSearchItemItemOwner | None = None
    person: LeadSearchItemItemPerson | None = None
    organization: LeadSearchItemItemPerson | None = None
    phones: tuple[str, ...] | None = None
    emails: tuple[str, ...] | None = None
    custom_fields: tuple[str, ...] | None = None
    notes: tuple[str, ...] | None = None
    value: int | None = None
    currency: str | None = None
    visible_to: int | None = None
    is_archived: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadSearchItem(ModelBase):
    result_score: float | None = None
    item: LeadSearchItemItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchLeadsResponseData(ModelBase):
    items: tuple[LeadSearchItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchLeadsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchLeadsResponse(ModelBase):
    success: bool | None = None
    data: SearchLeadsResponseData | None = None
    additional_data: SearchLeadsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ConvertLeadToDealResponseData(ModelBase):
    conversion_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ConvertLeadToDealResponse(ModelBase):
    success: bool | None = None
    data: ConvertLeadToDealResponseData | None = None
    additional_data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadConversionStatusResponseData(ModelBase):
    lead_id: str | None = None
    deal_id: int | None = None
    conversion_id: str | None = None
    status: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadConversionStatusResponse(ModelBase):
    success: bool | None = None
    data: GetLeadConversionStatusResponseData | None = None
    additional_data: dict[str, Any] | None = None
