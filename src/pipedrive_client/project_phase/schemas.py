import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectsPhasesQuery(ModelBase):
    board_id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectPhaseRequest(ModelBase):
    name: str
    board_id: int
    order_nr: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProjectPhaseRequest(ModelBase):
    name: str | None = None
    board_id: int | None = None
    order_nr: int | None = None
