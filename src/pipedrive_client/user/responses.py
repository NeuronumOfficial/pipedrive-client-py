import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UserAccess(ModelBase):
    app: str | None = None
    admin: bool | None = None
    permission_set_id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class BaseUser(ModelBase):
    id: int | None = None
    name: str | None = None
    default_currency: str | None = None
    locale: str | None = None
    lang: int | None = None
    email: str | None = None
    phone: str | None = None
    activated: bool | None = None
    last_login: str | None = None
    created: str | None = None
    modified: str | None = None
    has_created_company: bool | None = None
    access: tuple[UserAccess, ...] | None = None
    active_flag: bool | None = None
    timezone_name: str | None = None
    timezone_offset: str | None = None
    role_id: int | None = None
    icon_url: str | None = None
    is_you: bool | None = None
    is_deleted: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUsersResponse(ModelBase):
    success: bool | None = None
    data: tuple[BaseUser, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddUserResponse(ModelBase):
    success: bool | None = None
    data: BaseUser | None = None


FindUsersByNameResponse = GetUsersResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetCurrentUserResponseDataLanguage(ModelBase):
    language_code: str | None = None
    country_code: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetCurrentUserResponseData(ModelBase):
    id: int | None = None
    name: str | None = None
    default_currency: str | None = None
    locale: str | None = None
    lang: int | None = None
    email: str | None = None
    phone: str | None = None
    activated: bool | None = None
    last_login: str | None = None
    created: str | None = None
    modified: str | None = None
    has_created_company: bool | None = None
    access: tuple[UserAccess, ...] | None = None
    active_flag: bool | None = None
    timezone_name: str | None = None
    timezone_offset: str | None = None
    role_id: int | None = None
    icon_url: str | None = None
    is_you: bool | None = None
    is_deleted: bool | None = None
    company_id: int | None = None
    company_name: str | None = None
    company_domain: str | None = None
    company_country: str | None = None
    company_industry: str | None = None
    language: GetCurrentUserResponseDataLanguage | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetCurrentUserResponse(ModelBase):
    success: bool | None = None
    data: GetCurrentUserResponseData | None = None


GetUserResponse = AddUserResponse


UpdateUserResponse = AddUserResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserPermissionsResponseData(ModelBase):
    can_add_custom_fields: bool | None = None
    can_add_products: bool | None = None
    can_add_prospects_as_leads: bool | None = None
    can_bulk_edit_items: bool | None = None
    can_change_visibility_of_items: bool | None = None
    can_convert_deals_to_leads: bool | None = None
    can_create_own_workflow: bool | None = None
    can_delete_activities: bool | None = None
    can_delete_custom_fields: bool | None = None
    can_delete_deals: bool | None = None
    can_edit_custom_fields: bool | None = None
    can_edit_deals_closed_date: bool | None = None
    can_edit_products: bool | None = None
    can_edit_shared_filters: bool | None = None
    can_export_data_from_lists: bool | None = None
    can_follow_other_users: bool | None = None
    can_merge_deals: bool | None = None
    can_merge_organizations: bool | None = None
    can_merge_people: bool | None = None
    can_modify_labels: bool | None = None
    can_see_company_wide_statistics: bool | None = None
    can_see_deals_list_summary: bool | None = None
    can_see_hidden_items_names: bool | None = None
    can_see_other_users: bool | None = None
    can_see_other_users_statistics: bool | None = None
    can_see_security_dashboard: bool | None = None
    can_share_filters: bool | None = None
    can_share_insights: bool | None = None
    can_use_api: bool | None = None
    can_use_email_tracking: bool | None = None
    can_use_import: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserPermissionsResponse(ModelBase):
    success: bool | None = None
    data: GetUserPermissionsResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RoleAssignment(ModelBase):
    parent_role_id: int | None = None
    name: str | None = None
    user_id: int | None = None
    role_id: int | None = None
    active_flag: bool | None = None
    type: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserRoleAssignmentsResponseAdditionalDataPagination(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserRoleAssignmentsResponseAdditionalData(ModelBase):
    pagination: GetUserRoleAssignmentsResponseAdditionalDataPagination | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserRoleAssignmentsResponse(ModelBase):
    success: bool | None = None
    data: tuple[RoleAssignment, ...] | None = None
    additional_data: GetUserRoleAssignmentsResponseAdditionalData | None = None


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
class GetUserRoleSettingsResponse(ModelBase):
    success: bool | None = None
    data: RoleSettings | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserFollowersResponseDataItem(ModelBase):
    user_id: int | None = None
    add_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserFollowersResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserFollowersResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetUserFollowersResponseDataItem, ...] | None = None
    additional_data: GetUserFollowersResponseAdditionalData | None = None
