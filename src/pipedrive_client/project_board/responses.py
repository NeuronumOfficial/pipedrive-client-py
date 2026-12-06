from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsBoardsResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    order_nr: int | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsBoardsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProjectsBoardsResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectBoardResponse(ModelBase):
    success: bool | None = None
    data: GetProjectsBoardsResponseDataItem | None = None


GetProjectsBoardResponse = AddProjectBoardResponse


UpdateProjectBoardResponse = AddProjectBoardResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectBoardResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectBoardResponse(ModelBase):
    success: bool | None = None
    data: DeleteProjectBoardResponseData | None = None
