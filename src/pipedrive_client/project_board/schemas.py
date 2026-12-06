import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectBoardRequest(ModelBase):
    name: str
    order_nr: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProjectBoardRequest(ModelBase):
    name: str | None = None
    order_nr: int | None = None
