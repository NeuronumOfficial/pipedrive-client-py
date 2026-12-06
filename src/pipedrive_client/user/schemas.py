from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UserAccess(ModelBase):
    app: (
        Literal[
            "global",
            "sales",
            "campaigns",
            "projects",
            "account_settings",
            "partnership",
            "nova",
        ]
    )
    admin: bool | None = None
    permission_set_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddUserRequest(ModelBase):
    email: str
    access: list[UserAccess] | None = None
    active_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FindUsersByNameQuery(ModelBase):
    term: str
    search_by_email: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateUserRequest(ModelBase):
    active_flag: bool


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserRoleAssignmentsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserFollowersQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None
