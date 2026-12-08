import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserConnectionsResponseData(ModelBase):
    google: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserConnectionsResponse(ModelBase):
    success: bool | None = None
    data: GetUserConnectionsResponseData | None = None
