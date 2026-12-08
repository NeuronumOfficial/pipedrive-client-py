from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadsQuery(ModelBase):
    limit: int | None = None
    start: int | None = None
    owner_id: int | None = None
    person_id: int | None = None
    organization_id: int | None = None
    filter_id: int | None = None
    updated_since: str | None = None
    sort: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddLeadRequestValue(ModelBase):
    amount: float
    currency: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddLeadRequest(ModelBase):
    title: str
    owner_id: int | None = None
    label_ids: list[str] | None = None
    person_id: int | None = None
    organization_id: int | None = None
    value: AddLeadRequestValue | None = None
    expected_close_date: str | None = None
    visible_to: Literal["1", "3", "5", "7"] | None = None
    was_seen: bool | None = None
    origin_id: str | None = None
    channel: int | None = None
    channel_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetArchivedLeadsQuery(ModelBase):
    limit: int | None = None
    start: int | None = None
    owner_id: int | None = None
    person_id: int | None = None
    organization_id: int | None = None
    filter_id: int | None = None
    sort: (
        Literal[
            "id",
            "title",
            "owner_id",
            "creator_id",
            "was_seen",
            "expected_close_date",
            "next_activity_id",
            "add_time",
            "update_time",
        ]
        | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateLeadRequest(ModelBase):
    title: str | None = None
    owner_id: int | None = None
    label_ids: list[str] | None = None
    person_id: int | None = None
    organization_id: int | None = None
    is_archived: bool | None = None
    archive_reason: str | None = None
    value: AddLeadRequestValue | None = None
    expected_close_date: str | None = None
    visible_to: Literal["1", "3", "5", "7"] | None = None
    was_seen: bool | None = None
    channel: int | None = None
    channel_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchLeadsQuery(ModelBase):
    term: str
    fields: list[Literal["custom_fields", "notes", "title"]] | None = None
    exact_match: bool | None = None
    person_id: int | None = None
    organization_id: int | None = None
    include_fields: list[Literal["lead.was_seen"]] | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ConvertLeadToDealRequest(ModelBase):
    stage_id: int | None = None
    pipeline_id: int | None = None
