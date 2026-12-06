from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ProjectTemplate(ModelBase):
    id: int | None = None
    title: str | None = None
    description: str | None = None
    projects_board_id: int | None = None
    owner_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectTemplatesResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectTemplatesResponse(ModelBase):
    success: bool | None = None
    data: tuple[ProjectTemplate, ...] | None = None
    additional_data: GetProjectTemplatesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectTemplateResponse(ModelBase):
    success: bool | None = None
    data: ProjectTemplate | None = None
    additional_data: dict[str, Any] | None = None
