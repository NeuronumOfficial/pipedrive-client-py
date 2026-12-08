from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectPlanResponseDataItem(ModelBase):
    item_id: float | None = None
    item_type: str | None = None
    phase_id: float | None = None
    group_id: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectPlanResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProjectPlanResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PutProjectPlanActivityResponse(ModelBase):
    success: bool | None = None
    data: GetProjectPlanResponseDataItem | None = None
    additional_data: dict[str, Any] | None = None


PutProjectPlanTaskResponse = PutProjectPlanActivityResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectGroupsResponseDataItem(ModelBase):
    id: float | None = None
    name: str | None = None
    order_nr: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectGroupsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProjectGroupsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class TaskResponseObject(ModelBase):
    id: int | None = None
    title: str | None = None
    project_id: float | None = None
    description: str | None = None
    parent_task_id: float | None = None
    assignee_id: float | None = None
    assignee_ids: tuple[float, ...] | None = None
    done: float | None = None
    due_date: str | None = None
    creator_id: float | None = None
    add_time: str | None = None
    update_time: str | None = None
    marked_as_done_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectTasksResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectTasksResponse(ModelBase):
    success: bool | None = None
    data: tuple[TaskResponseObject, ...] | None = None
    additional_data: GetProjectTasksResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ActivityCollectionResponseObject(ModelBase):
    due_date: str | None = None
    due_time: str | None = None
    duration: str | None = None
    deal_id: int | None = None
    lead_id: str | None = None
    person_id: int | None = None
    project_id: int | None = None
    org_id: int | None = None
    location: str | None = None
    public_description: str | None = None
    outcome: int | None = None
    id: int | None = None
    done: bool | None = None
    subject: str | None = None
    type: str | None = None
    user_id: int | None = None
    busy_flag: bool | None = None
    company_id: int | None = None
    conference_meeting_client: str | None = None
    conference_meeting_url: str | None = None
    conference_meeting_id: str | None = None
    add_time: str | None = None
    marked_as_done_time: str | None = None
    active_flag: bool | None = None
    update_time: str | None = None
    update_user_id: int | None = None
    source_timezone: str | None = None
    location_subpremise: str | None = None
    location_street_number: str | None = None
    location_route: str | None = None
    location_sublocality: str | None = None
    location_locality: str | None = None
    location_admin_area_level_1: str | None = None
    location_admin_area_level_2: str | None = None
    location_country: str | None = None
    location_postal_code: str | None = None
    location_formatted_address: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectActivitiesResponse(ModelBase):
    success: bool | None = None
    data: tuple[ActivityCollectionResponseObject, ...] | None = None
    additional_data: GetProjectTasksResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Project(ModelBase):
    id: int | None = None
    title: str | None = None
    description: str | None = None
    status: str | None = None
    board_id: int | None = None
    phase_id: int | None = None
    owner_id: int | None = None
    start_date: str | None = None
    end_date: str | None = None
    deal_ids: tuple[int, ...] | None = None
    person_ids: tuple[int, ...] | None = None
    org_ids: tuple[int, ...] | None = None
    label_ids: tuple[int, ...] | None = None
    health_status: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    status_change_time: str | None = None
    archive_time: str | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsResponse(ModelBase):
    success: bool | None = None
    data: tuple[Project, ...] | None = None
    additional_data: GetProjectTasksResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectResponse(ModelBase):
    success: bool | None = None
    data: Project | None = None


GetArchivedProjectsResponse = GetProjectsResponse


GetProjectResponse = AddProjectResponse


UpdateProjectResponse = AddProjectResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectResponse(ModelBase):
    success: bool | None = None
    data: DeleteProjectResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponseDataItemsItemItemPhase(ModelBase):
    id: int | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponseDataItemsItemItemOrganization(ModelBase):
    id: int | None = None
    name: str | None = None
    address: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponseDataItemsItemItemDeal(ModelBase):
    id: int | None = None
    title: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponseDataItemsItemItem(ModelBase):
    id: int | None = None
    type: str | None = None
    title: str | None = None
    status: str | None = None
    owner: DeleteProjectResponseData | None = None
    board_id: int | None = None
    phase: SearchProjectsResponseDataItemsItemItemPhase | None = None
    person: SearchProjectsResponseDataItemsItemItemPhase | None = None
    organization: SearchProjectsResponseDataItemsItemItemOrganization | None = None
    deal: SearchProjectsResponseDataItemsItemItemDeal | None = None
    deal_count: int | None = None
    description: str | None = None
    end_date: str | None = None
    custom_fields: tuple[str, ...] | None = None
    notes: tuple[str, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponseDataItemsItem(ModelBase):
    result_score: float | None = None
    item: SearchProjectsResponseDataItemsItemItem | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponseData(ModelBase):
    items: tuple[SearchProjectsResponseDataItemsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchProjectsResponse(ModelBase):
    success: bool | None = None
    data: SearchProjectsResponseData | None = None
    additional_data: GetProjectTasksResponseAdditionalData | None = None


ArchiveProjectResponse = AddProjectResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectChangelogResponseDataItem(ModelBase):
    change_source: str | None = None
    change_source_user_agent: str | None = None
    time: str | None = None
    new_values: dict[str, Any] | None = None
    old_values: dict[str, Any] | None = None
    actor_user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectChangelogResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProjectChangelogResponseDataItem, ...] | None = None
    additional_data: GetProjectTasksResponseAdditionalData | None = None
