from typing import Any, Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationChangelogQuery(ModelBase):
    cursor: str | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFilesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    sort: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationUpdatesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    all_changes: str | None = None
    items: list[str] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationMailMessagesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    include_body: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergeOrganizationsRequest(ModelBase):
    merge_with_id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationsQuery(ModelBase):
    filter_id: int | None = None
    ids: list[int] | None = None
    owner_id: int | None = None
    updated_since: str | None = None
    updated_until: str | None = None
    sort_by: Literal["id", "update_time", "add_time"] | None = None
    sort_direction: Literal["asc", "desc"] | None = None
    include_fields: (
        list[
            Literal[
                "next_activity_id",
                "last_activity_id",
                "open_deals_count",
                "related_open_deals_count",
                "closed_deals_count",
                "related_closed_deals_count",
                "email_messages_count",
                "people_count",
                "activities_count",
                "done_activities_count",
                "undone_activities_count",
                "files_count",
                "notes_count",
                "followers_count",
                "won_deals_count",
                "related_won_deals_count",
                "lost_deals_count",
                "related_lost_deals_count",
                "smart_bcc_email",
            ]
        ]
        | None
    ) = None
    custom_fields: list[str] | None = None
    include_option_labels: bool | None = None
    include_labels: bool | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationItemAddress(ModelBase):
    value: str | None = None
    country: str | None = None
    admin_area_level_1: str | None = None
    admin_area_level_2: str | None = None
    locality: str | None = None
    sublocality: str | None = None
    route: str | None = None
    street_number: str | None = None
    subpremise: str | None = None
    postal_code: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationRequest(ModelBase):
    name: str
    owner_id: int | None = None
    add_time: str | None = None
    visible_to: int | None = None
    label_ids: list[int] | None = None
    address: OrganizationItemAddress | None = None
    website: str | None = None
    linkedin: str | None = None
    industry: int | None = None
    annual_revenue: int | None = None
    employee_count: int | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationQuery(ModelBase):
    include_fields: (
        list[
            Literal[
                "next_activity_id",
                "last_activity_id",
                "open_deals_count",
                "related_open_deals_count",
                "closed_deals_count",
                "related_closed_deals_count",
                "email_messages_count",
                "people_count",
                "activities_count",
                "done_activities_count",
                "undone_activities_count",
                "files_count",
                "notes_count",
                "followers_count",
                "won_deals_count",
                "related_won_deals_count",
                "lost_deals_count",
                "related_lost_deals_count",
                "smart_bcc_email",
            ]
        ]
        | None
    ) = None
    custom_fields: list[str] | None = None
    include_option_labels: bool | None = None
    include_labels: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateOrganizationRequest(ModelBase):
    name: str | None = None
    owner_id: int | None = None
    visible_to: int | None = None
    label_ids: list[int] | None = None
    address: OrganizationItemAddress | None = None
    website: str | None = None
    linkedin: str | None = None
    industry: int | None = None
    annual_revenue: int | None = None
    employee_count: int | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFollowersQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFollowerRequest(ModelBase):
    user_id: int


GetOrganizationFollowersChangelogQuery = GetOrganizationFollowersQuery


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchOrganizationQuery(ModelBase):
    term: str
    fields: list[Literal["address", "custom_fields", "notes", "name"]] | None = None
    exact_match: bool | None = None
    limit: int | None = None
    cursor: str | None = None
