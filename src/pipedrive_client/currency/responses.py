import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetCurrenciesResponseDataItem(ModelBase):
    id: int | None = None
    code: str | None = None
    name: str | None = None
    decimal_points: int | None = None
    symbol: str | None = None
    active_flag: bool | None = None
    is_custom_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetCurrenciesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetCurrenciesResponseDataItem, ...] | None = None
