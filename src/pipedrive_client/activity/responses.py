from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivitiesResponseDataItemLocation(ModelBase):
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
class GetActivitiesResponseDataItemParticipantsItem(ModelBase):
    person_id: int | None = None
    primary: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivitiesResponseDataItemAttendeesItem(ModelBase):
    email: str | None = None
    name: str | None = None
    status: str | None = None
    is_organizer: bool | None = None
    person_id: int | None = None
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivitiesResponseDataItem(ModelBase):
    id: int | None = None
    subject: str | None = None
    type: str | None = None
    owner_id: int | None = None
    creator_user_id: int | None = None
    is_deleted: bool | None = None
    add_time: str | None = None
    update_time: str | None = None
    deal_id: int | None = None
    lead_id: str | None = None
    person_id: int | None = None
    org_id: int | None = None
    project_id: int | None = None
    due_date: str | None = None
    due_time: str | None = None
    duration: str | None = None
    busy: bool | None = None
    done: bool | None = None
    marked_as_done_time: str | None = None
    location: GetActivitiesResponseDataItemLocation | None = None
    participants: tuple[GetActivitiesResponseDataItemParticipantsItem, ...] | None = None
    attendees: tuple[GetActivitiesResponseDataItemAttendeesItem, ...] | None = None
    conference_meeting_client: str | None = None
    conference_meeting_url: str | None = None
    conference_meeting_id: str | None = None
    public_description: str | None = None
    priority: int | None = None
    outcome: int | None = None
    note: str | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivitiesResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivitiesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetActivitiesResponseDataItem, ...] | None = None
    additional_data: GetActivitiesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddActivityResponse(ModelBase):
    success: bool | None = None
    data: GetActivitiesResponseDataItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteActivityResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteActivityResponse(ModelBase):
    success: bool | None = None
    data: DeleteActivityResponseData | None = None


GetActivityResponse = AddActivityResponse


UpdateActivityResponse = AddActivityResponse
