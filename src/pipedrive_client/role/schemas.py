from typing import Any, Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddRoleRequest(ModelBase):
    name: str
    parent_role_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateRoleRequest(ModelBase):
    parent_role_id: int | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteRoleAssignmentRequest(ModelBase):
    user_id: int


GetRoleAssignmentsQuery = GetRolesQuery


AddRoleAssignmentRequest = DeleteRoleAssignmentRequest


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrUpdateRoleSettingRequest(ModelBase):
    setting_key: (
        Literal[
            "deal_default_visibility",
            "lead_default_visibility",
            "org_default_visibility",
            "person_default_visibility",
            "product_default_visibility",
        ]
    )
    value: Literal[1, 3, 5, 7]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolePipelinesQuery(ModelBase):
    visible: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateRolePipelinesRequest(ModelBase):
    visible_pipeline_ids: dict[str, Any]
