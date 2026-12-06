from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineConversionStatisticsQuery(ModelBase):
    start_date: str
    end_date: str
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelineDealsQuery(ModelBase):
    filter_id: int | None = None
    user_id: int | None = None
    everyone: Literal[0, 1] | None = None
    stage_id: int | None = None
    start: int | None = None
    limit: int | None = None
    get_summary: Literal[0, 1] | None = None
    totals_convert_currency: str | None = None


GetPipelineMovementStatisticsQuery = GetPipelineConversionStatisticsQuery


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPipelinesQuery(ModelBase):
    sort_by: Literal["id", "update_time", "add_time"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPipelineRequest(ModelBase):
    name: str
    is_deal_probability_enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdatePipelineRequest(ModelBase):
    name: str | None = None
    is_deal_probability_enabled: bool | None = None
