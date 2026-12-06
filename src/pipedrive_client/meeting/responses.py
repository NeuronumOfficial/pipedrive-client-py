import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SaveUserProviderLinkResponseData(ModelBase):
    message: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SaveUserProviderLinkResponse(ModelBase):
    success: bool | None = None
    data: SaveUserProviderLinkResponseData | None = None


DeleteUserProviderLinkResponse = SaveUserProviderLinkResponse
