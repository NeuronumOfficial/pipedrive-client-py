from typing import Any, Literal

import attr

from pipedrive_client.base_schema import ModelBase, register_renames


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddGoalRequest(ModelBase):
    assignee: dict[str, Any]
    type: dict[str, Any]
    expected_outcome: dict[str, Any]
    duration: dict[str, Any]
    interval: Literal["weekly", "monthly", "quarterly", "yearly"]
    title: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetGoalsQuery(ModelBase):
    type_name: (
        Literal[
            "deals_won",
            "deals_progressed",
            "activities_completed",
            "activities_added",
            "deals_started",
        ]
        | None
    ) = None
    title: str | None = None
    is_active: bool | None = None
    assignee_id: int | None = None
    assignee_type: Literal["person", "company", "team"] | None = None
    expected_outcome_target: float | None = None
    expected_outcome_tracking_metric: Literal["quantity", "sum"] | None = None
    expected_outcome_currency_id: int | None = None
    type_params_pipeline_id: list[int] | None = None
    type_params_stage_id: int | None = None
    type_params_activity_type_id: list[int] | None = None
    period_start: str | None = None
    period_end: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateGoalRequest(ModelBase):
    title: str | None = None
    assignee: dict[str, Any] | None = None
    type: dict[str, Any] | None = None
    expected_outcome: dict[str, Any] | None = None
    duration: dict[str, Any] | None = None
    interval: Literal["weekly", "monthly", "quarterly", "yearly"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetGoalResultQuery(ModelBase):
    period_start: str
    period_end: str
    timezone: str | None = None


register_renames(
    GetGoalsQuery,
    type_name="type.name",
    assignee_id="assignee.id",
    assignee_type="assignee.type",
    expected_outcome_target="expected_outcome.target",
    expected_outcome_tracking_metric="expected_outcome.tracking_metric",
    expected_outcome_currency_id="expected_outcome.currency_id",
    type_params_pipeline_id="type.params.pipeline_id",
    type_params_stage_id="type.params.stage_id",
    type_params_activity_type_id="type.params.activity_type_id",
    period_start="period.start",
    period_end="period.end",
)
register_renames(GetGoalResultQuery, period_start="period.start", period_end="period.end")
