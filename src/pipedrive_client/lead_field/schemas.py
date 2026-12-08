import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadFieldsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
