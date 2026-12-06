from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetStageDealsQuery(ModelBase):
    filter_id: int | None = None
    user_id: int | None = None
    everyone: Literal[0, 1] | None = None
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetStagesQuery(ModelBase):
    pipeline_id: int | None = None
    sort_by: Literal["id", "update_time", "add_time", "order_nr"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddStageRequest(ModelBase):
    name: str
    pipeline_id: int
    deal_probability: int | None = None
    is_deal_rot_enabled: bool | None = None
    days_to_rotten: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateStageRequest(ModelBase):
    name: str | None = None
    pipeline_id: int | None = None
    deal_probability: int | None = None
    is_deal_rot_enabled: bool | None = None
    days_to_rotten: int | None = None
