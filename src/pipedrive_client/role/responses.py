import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class FullRole(ModelBase):
    parent_role_id: int | None = None
    name: str | None = None
    id: int | None = None
    active_flag: bool | None = None
    assignment_count: str | None = None
    sub_role_count: str | None = None
    level: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolesResponseAdditionalDataPagination(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolesResponseAdditionalData(ModelBase):
    pagination: GetRolesResponseAdditionalDataPagination | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolesResponse(ModelBase):
    success: bool | None = None
    data: tuple[FullRole, ...] | None = None
    additional_data: GetRolesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddRolesResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddRoleResponse(ModelBase):
    success: bool | None = None
    data: AddRolesResponseData | None = None


DeleteRoleResponse = AddRoleResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SubRole(ModelBase):
    parent_role_id: int | None = None
    name: str | None = None
    id: int | None = None
    active_flag: bool | None = None
    assignment_count: str | None = None
    sub_role_count: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RoleSettings(ModelBase):
    deal_default_visibility: float | None = None
    lead_default_visibility: float | None = None
    org_default_visibility: float | None = None
    person_default_visibility: float | None = None
    product_default_visibility: float | None = None
    deal_access_level: float | None = None
    org_access_level: float | None = None
    person_access_level: float | None = None
    product_access_level: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRoleResponseAdditionalData(ModelBase):
    settings: RoleSettings | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRoleResponse(ModelBase):
    success: bool | None = None
    data: SubRole | None = None
    additional_data: GetRoleResponseAdditionalData | None = None


UpdateRoleResponse = AddRoleResponse


DeleteRoleAssignmentResponse = AddRoleResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RoleAssignment(ModelBase):
    parent_role_id: int | None = None
    name: str | None = None
    user_id: int | None = None
    role_id: int | None = None
    active_flag: bool | None = None
    type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRoleAssignmentsResponse(ModelBase):
    success: bool | None = None
    data: tuple[RoleAssignment, ...] | None = None
    additional_data: GetRolesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddRoleAssignmentResponseData(ModelBase):
    user_id: int | None = None
    role_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddRoleAssignmentResponse(ModelBase):
    success: bool | None = None
    data: AddRoleAssignmentResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRoleSettingsResponse(ModelBase):
    success: bool | None = None
    data: RoleSettings | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrUpdateRoleSettingResponseData(ModelBase):
    id: int | None = None
    deal_default_visibility: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrUpdateRoleSettingResponse(ModelBase):
    success: bool | None = None
    data: AddOrUpdateRoleSettingResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolePipelinesResponseData(ModelBase):
    pipeline_ids: tuple[float, ...] | None = None
    visible: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRolePipelinesResponse(ModelBase):
    success: bool | None = None
    data: GetRolePipelinesResponseData | None = None


UpdateRolePipelinesResponse = GetRolePipelinesResponse
