import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class BaseTeam(ModelBase):
    id: int | None = None
    name: str | None = None
    description: str | None = None
    manager_id: int | None = None
    users: tuple[int, ...] | None = None
    active_flag: float | None = None
    deleted_flag: float | None = None
    add_time: str | None = None
    created_by_user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTeamsResponse(ModelBase):
    success: bool | None = None
    data: tuple[BaseTeam, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddTeamResponse(ModelBase):
    success: bool | None = None
    data: BaseTeam | None = None


GetTeamResponse = AddTeamResponse


UpdateTeamResponse = AddTeamResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTeamUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[int, ...] | None = None


AddTeamUserResponse = GetTeamUsersResponse


DeleteTeamUserResponse = GetTeamUsersResponse


GetUserTeamsResponse = GetTeamsResponse
