import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PermissionSet(ModelBase):
    id: str | None = None
    name: str | None = None
    description: str | None = None
    app: str | None = None
    type: str | None = None
    assignment_count: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPermissionSetsResponse(ModelBase):
    success: bool | None = None
    data: tuple[PermissionSet, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPermissionSetResponse(ModelBase):
    id: str | None = None
    name: str | None = None
    description: str | None = None
    app: str | None = None
    type: str | None = None
    assignment_count: int | None = None
    contents: tuple[str, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPermissionSetAssignmentsResponseDataItem(ModelBase):
    user_id: int | None = None
    permission_set_id: str | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPermissionSetAssignmentsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetPermissionSetAssignmentsResponseDataItem, ...] | None = None
