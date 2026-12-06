from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsPhasesResponseDataItem(ModelBase):
    id: int | None = None
    name: str | None = None
    board_id: int | None = None
    order_nr: int | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsPhasesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetProjectsPhasesResponseDataItem, ...] | None = None
    additional_data: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectPhaseResponse(ModelBase):
    success: bool | None = None
    data: GetProjectsPhasesResponseDataItem | None = None


GetProjectsPhaseResponse = AddProjectPhaseResponse


UpdateProjectPhaseResponse = AddProjectPhaseResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectPhaseResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectPhaseResponse(ModelBase):
    success: bool | None = None
    data: DeleteProjectPhaseResponseData | None = None
