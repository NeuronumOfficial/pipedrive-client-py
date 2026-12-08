from typing import Any, Literal

import attr

from pipedrive_client.base_schema import FileContent, ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonChangelogQuery(ModelBase):
    cursor: str | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFilesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    sort: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonUpdatesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    all_changes: str | None = None
    items: list[str] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonMailMessagesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    include_body: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MergePersonsRequest(ModelBase):
    merge_with_id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonPictureRequest(ModelBase):
    file: FileContent
    crop_x: int | None = None
    crop_y: int | None = None
    crop_width: int | None = None
    crop_height: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonProductsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonsQuery(ModelBase):
    filter_id: int | None = None
    ids: list[int] | None = None
    owner_id: int | None = None
    org_id: int | None = None
    deal_id: int | None = None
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
                "participant_open_deals_count",
                "participant_closed_deals_count",
                "email_messages_count",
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
                "last_incoming_mail_time",
                "last_outgoing_mail_time",
                "marketing_status",
                "doi_status",
                "track_open",
                "track_click",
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
class PersonItemEmail(ModelBase):
    value: str | None = None
    primary: bool | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PersonItemAddress(ModelBase):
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
class AddPersonRequest(ModelBase):
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    owner_id: int | None = None
    org_id: int | None = None
    add_time: str | None = None
    emails: list[PersonItemEmail] | None = None
    phones: list[PersonItemEmail] | None = None
    visible_to: int | None = None
    label_ids: list[int] | None = None
    postal_address: PersonItemAddress | None = None
    notes: str | None = None
    im: list[PersonItemEmail] | None = None
    birthday: str | None = None
    job_title: str | None = None
    marketing_status: Literal["no_consent", "unsubscribed", "subscribed", "archived"] | None = None
    track_open: Literal["no_preference_set", "consent_given", "consent_declined"] | None = None
    track_click: Literal["no_preference_set", "consent_given", "consent_declined"] | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonQuery(ModelBase):
    include_fields: (
        list[
            Literal[
                "next_activity_id",
                "last_activity_id",
                "open_deals_count",
                "related_open_deals_count",
                "closed_deals_count",
                "related_closed_deals_count",
                "participant_open_deals_count",
                "participant_closed_deals_count",
                "email_messages_count",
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
                "last_incoming_mail_time",
                "last_outgoing_mail_time",
                "marketing_status",
                "doi_status",
                "track_open",
                "track_click",
                "smart_bcc_email",
            ]
        ]
        | None
    ) = None
    custom_fields: list[str] | None = None
    include_option_labels: bool | None = None
    include_labels: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdatePersonRequest(ModelBase):
    name: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    owner_id: int | None = None
    org_id: int | None = None
    emails: list[PersonItemEmail] | None = None
    phones: list[PersonItemEmail] | None = None
    visible_to: int | None = None
    label_ids: list[int] | None = None
    postal_address: PersonItemAddress | None = None
    notes: str | None = None
    im: list[PersonItemEmail] | None = None
    birthday: str | None = None
    job_title: str | None = None
    marketing_status: Literal["no_consent", "unsubscribed", "subscribed", "archived"] | None = None
    track_open: Literal["no_preference_set", "consent_given", "consent_declined"] | None = None
    track_click: Literal["no_preference_set", "consent_given", "consent_declined"] | None = None
    custom_fields: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFollowersQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFollowerRequest(ModelBase):
    user_id: int


GetPersonFollowersChangelogQuery = GetPersonFollowersQuery


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchPersonsQuery(ModelBase):
    term: str
    fields: list[Literal["custom_fields", "email", "notes", "phone", "name"]] | None = None
    exact_match: bool | None = None
    organization_id: int | None = None
    include_fields: list[Literal["person.picture"]] | None = None
    limit: int | None = None
    cursor: str | None = None
