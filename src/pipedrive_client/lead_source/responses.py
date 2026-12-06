import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadSource(ModelBase):
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadSourcesResponse(ModelBase):
    success: bool | None = None
    data: tuple[LeadSource, ...] | None = None
