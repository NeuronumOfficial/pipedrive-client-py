from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFieldsQuery(ModelBase):
    ids: list[int]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldsQuery(ModelBase):
    include_fields: (
        list[Literal[
            "ui_visibility",
            "important_fields",
            "required_fields",
        ]] | None
    ) = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldRequestOptionsItem(ModelBase):
    label: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldRequestUiVisibilityShowInAddDealDialog(ModelBase):
    show: bool | None = None
    order: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldRequestUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    show_in_add_deal_dialog: (
        AddOrganizationFieldRequestUiVisibilityShowInAddDealDialog | None
    ) = None
    show_in_add_person_dialog: (
        AddOrganizationFieldRequestUiVisibilityShowInAddDealDialog | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldRequestImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldRequestRequiredFields(ModelBase):
    enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationFieldRequest(ModelBase):
    field_name: str
    field_type: (
        Literal[
            "varchar",
            "text",
            "double",
            "phone",
            "date",
            "daterange",
            "time",
            "timerange",
            "set",
            "enum",
            "varchar_auto",
            "address",
            "monetary",
            "org",
            "people",
            "user",
        ]
    )
    options: list[AddOrganizationFieldRequestOptionsItem] | None = None
    ui_visibility: AddOrganizationFieldRequestUiVisibility | None = None
    important_fields: AddOrganizationFieldRequestImportantFields | None = None
    required_fields: AddOrganizationFieldRequestRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationFieldQuery(ModelBase):
    include_fields: (
        list[Literal[
            "ui_visibility",
            "important_fields",
            "required_fields",
        ]] | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateOrganizationFieldRequest(ModelBase):
    field_name: str | None = None
    ui_visibility: AddOrganizationFieldRequestUiVisibility | None = None
    important_fields: AddOrganizationFieldRequestImportantFields | None = None
    required_fields: AddOrganizationFieldRequestRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationFieldOptionsRequestItem(ModelBase):
    id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateOrganizationFieldOptionsRequestItem(ModelBase):
    id: int
    label: str
