from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTasksQuery(ModelBase):
    cursor: str | None = None
    limit: int | None = None
    is_done: bool | None = None
    is_milestone: bool | None = None
    assignee_id: int | None = None
    project_id: int | None = None
    parent_task_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddTaskRequest(ModelBase):
    title: str
    project_id: int
    parent_task_id: int | None = None
    description: str | None = None
    done: Literal[0, 1] | None = None
    milestone: Literal[0, 1] | None = None
    due_date: str | None = None
    start_date: str | None = None
    assignee_id: int | None = None
    assignee_ids: list[int] | None = None
    priority: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateTaskRequest(ModelBase):
    title: str | None = None
    project_id: int | None = None
    parent_task_id: int | None = None
    description: str | None = None
    done: Literal[0, 1] | None = None
    milestone: Literal[0, 1] | None = None
    due_date: str | None = None
    start_date: str | None = None
    assignee_id: int | None = None
    assignee_ids: list[int] | None = None
    priority: int | None = None
