import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SaveUserProviderLinkRequest(ModelBase):
    user_provider_id: str
    user_id: int
    company_id: int
    marketplace_client_id: str
