from typing import Any, Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivitiesQuery(ModelBase):
    filter_id: int | None = None
    ids: list[int] | None = None
    owner_id: int | None = None
    deal_id: int | None = None
    lead_id: str | None = None
    person_id: int | None = None
    org_id: int | None = None
    done: bool | None = None
    updated_since: str | None = None
    updated_until: str | None = None
    sort_by: Literal["id", "update_time", "add_time", "due_date"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None
    include_fields: list[Literal["attendees"]] | None = None
    custom_fields: list[str] | None = None
    include_option_labels: bool | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddActivityRequestLocation(ModelBase):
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
class AddActivityRequestParticipantsItem(ModelBase):
    person_id: int | None = None
    primary: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddActivityRequestAttendeesItem(ModelBase):
    email: str | None = None
    name: str | None = None
    status: str | None = None
    is_organizer: bool | None = None
    person_id: int | None = None
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddActivityRequest(ModelBase):
    subject: str | None = None
    type: str | None = None
    owner_id: int | None = None
    deal_id: int | None = None
    lead_id: str | None = None
    org_id: int | None = None
    project_id: int | None = None
    due_date: str | None = None
    due_time: str | None = None
    duration: str | None = None
    busy: bool | None = None
    done: bool | None = None
    location: AddActivityRequestLocation | None = None
    participants: list[AddActivityRequestParticipantsItem] | None = None
    attendees: list[AddActivityRequestAttendeesItem] | None = None
    public_description: str | None = None
    priority: int | None = None
    outcome: int | None = None
    note: str | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityQuery(ModelBase):
    include_fields: list[Literal["attendees"]] | None = None
    custom_fields: list[str] | None = None
    include_option_labels: bool | None = None


UpdateActivityRequest = AddActivityRequest
