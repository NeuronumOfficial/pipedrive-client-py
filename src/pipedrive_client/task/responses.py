from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTasksResponseDataItem(ModelBase):
    id: int | None = None
    title: str | None = None
    creator_id: int | None = None
    description: str | None = None
    project_id: int | None = None
    is_done: bool | None = None
    is_milestone: bool | None = None
    due_date: str | None = None
    start_date: str | None = None
    parent_task_id: int | None = None
    assignee_ids: tuple[int, ...] | None = None
    priority: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    marked_as_done_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTasksResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTasksResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetTasksResponseDataItem, ...] | None = None
    additional_data: GetTasksResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddTaskResponse(ModelBase):
    success: bool | None = None
    data: GetTasksResponseDataItem | None = None
    additional_data: dict[str, Any] | None = None


GetTaskResponse = AddTaskResponse


UpdateTaskResponse = AddTaskResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteTaskResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteTaskResponse(ModelBase):
    success: bool | None = None
    data: DeleteTaskResponseData | None = None
    additional_data: dict[str, Any] | None = None
