import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GoalTypeParams(ModelBase):
    pipeline_id: tuple[int, ...] | None = None
    activity_type_id: tuple[int, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GoalType(ModelBase):
    name: str | None = None
    params: GoalTypeParams | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GoalAssignee(ModelBase):
    id: int | None = None
    type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GoalDuration(ModelBase):
    start: str | None = None
    end: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GoalExpectedOutcome(ModelBase):
    target: int | None = None
    tracking_metric: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Goal(ModelBase):
    id: str | None = None
    owner_id: int | None = None
    title: str | None = None
    type: GoalType | None = None
    assignee: GoalAssignee | None = None
    interval: str | None = None
    duration: GoalDuration | None = None
    expected_outcome: GoalExpectedOutcome | None = None
    is_active: bool | None = None
    report_ids: tuple[str, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddGoalResponseData(ModelBase):
    goal: Goal | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddGoalResponse(ModelBase):
    success: bool | None = None
    data: AddGoalResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetGoalsResponseData(ModelBase):
    goals: tuple[Goal, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetGoalsResponse(ModelBase):
    success: bool | None = None
    data: GetGoalsResponseData | None = None


UpdateGoalResponse = AddGoalResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteGoalResponse(ModelBase):
    success: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetGoalResultResponseData(ModelBase):
    progress: int | None = None
    goal: Goal | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetGoalResultResponse(ModelBase):
    success: bool | None = None
    data: GetGoalResultResponseData | None = None
