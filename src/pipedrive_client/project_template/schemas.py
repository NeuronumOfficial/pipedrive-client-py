import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectTemplatesQuery(ModelBase):
    cursor: str | None = None
    limit: int | None = None
