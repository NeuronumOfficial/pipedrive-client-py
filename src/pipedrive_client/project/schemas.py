from typing import Any, Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PutProjectPlanActivityRequest(ModelBase):
    phase_id: float | None = None
    group_id: float | None = None


PutProjectPlanTaskRequest = PutProjectPlanActivityRequest


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsQuery(ModelBase):
    filter_id: int | None = None
    status: str | None = None
    phase_id: int | None = None
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectRequest(ModelBase):
    title: str
    description: str | None = None
    status: str | None = None
    board_id: int | None = None
    phase_id: int | None = None
    owner_id: int | None = None
    start_date: str | None = None
    end_date: str | None = None
    deal_ids: list[int] | None = None
    person_ids: list[int] | None = None
    org_ids: list[int] | None = None
    label_ids: list[int] | None = None
    health_status: int | None = None
    template_id: int | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetArchivedProjectsQuery(ModelBase):
    filter_id: int | None = None
    status: str | None = None
    phase_id: int | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProjectRequest(ModelBase):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    board_id: int | None = None
    phase_id: int | None = None
    owner_id: int | None = None
    start_date: str | None = None
    end_date: str | None = None
    deal_ids: list[int] | None = None
    person_ids: list[int] | None = None
    org_ids: list[int] | None = None
    label_ids: list[int] | None = None
    health_status: int | None = None
    template_id: int | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsQuery(ModelBase):
    term: str
    fields: list[Literal["custom_fields", "notes", "title", "description"]] | None = None
    exact_match: bool | None = None
    person_id: int | None = None
    organization_id: int | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectChangelogQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None
