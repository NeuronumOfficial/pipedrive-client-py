import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UserSettingsItem(ModelBase):
    marketplace_team: bool | None = None
    list_limit: float | None = None
    beta_app: bool | None = None
    prevent_salesphone_callto_override: bool | None = None
    file_upload_destination: str | None = None
    callto_link_syntax: str | None = None
    autofill_deal_expected_close_date: bool | None = None
    person_duplicate_condition: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserSettingsResponse(ModelBase):
    success: bool | None = None
    data: UserSettingsItem | None = None
