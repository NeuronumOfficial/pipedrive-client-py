from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTeamsQuery(ModelBase):
    order_by: Literal["id", "name", "manager_id", "active_flag"] | None = None
    skip_users: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddTeamRequest(ModelBase):
    name: str
    manager_id: int
    description: str | None = None
    users: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetTeamQuery(ModelBase):
    skip_users: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateTeamRequest(ModelBase):
    name: str | None = None
    description: str | None = None
    manager_id: int | None = None
    users: list[int] | None = None
    active_flag: Literal[0, 1] | None = None
    deleted_flag: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddTeamUserRequest(ModelBase):
    users: list[int]


DeleteTeamUserRequest = AddTeamUserRequest


GetUserTeamsQuery = GetTeamsQuery
