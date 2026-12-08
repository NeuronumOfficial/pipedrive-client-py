from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNotesQuery(ModelBase):
    user_id: int | None = None
    lead_id: str | None = None
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    project_id: int | None = None
    task_id: int | None = None
    start: int | None = None
    limit: int | None = None
    sort: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    updated_since: str | None = None
    pinned_to_lead_flag: Literal[0, 1] | None = None
    pinned_to_deal_flag: Literal[0, 1] | None = None
    pinned_to_organization_flag: Literal[0, 1] | None = None
    pinned_to_person_flag: Literal[0, 1] | None = None
    pinned_to_project_flag: Literal[0, 1] | None = None
    pinned_to_task_flag: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddNoteRequest(ModelBase):
    content: str
    lead_id: str | None = None
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    project_id: int | None = None
    task_id: int | None = None
    user_id: int | None = None
    add_time: str | None = None
    pinned_to_lead_flag: Literal[0, 1] | None = None
    pinned_to_deal_flag: Literal[0, 1] | None = None
    pinned_to_organization_flag: Literal[0, 1] | None = None
    pinned_to_person_flag: Literal[0, 1] | None = None
    pinned_to_project_flag: Literal[0, 1] | None = None
    pinned_to_task_flag: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateNoteRequest(ModelBase):
    content: str | None = None
    lead_id: str | None = None
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    project_id: int | None = None
    task_id: int | None = None
    user_id: int | None = None
    add_time: str | None = None
    pinned_to_lead_flag: Literal[0, 1] | None = None
    pinned_to_deal_flag: Literal[0, 1] | None = None
    pinned_to_organization_flag: Literal[0, 1] | None = None
    pinned_to_person_flag: Literal[0, 1] | None = None
    pinned_to_project_flag: Literal[0, 1] | None = None
    pinned_to_task_flag: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNoteCommentsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddNoteCommentRequest(ModelBase):
    content: str


UpdateCommentForNoteRequest = AddNoteCommentRequest
