from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetInstallmentsQuery(ModelBase):
    deal_ids: list[int]
    cursor: str | None = None
    limit: int | None = None
    sort_by: Literal["id", "billing_date", "deal_id"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PostInstallmentRequest(ModelBase):
    description: str
    amount: float
    billing_date: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateInstallmentRequest(ModelBase):
    description: str | None = None
    amount: float | None = None
    billing_date: str | None = None
