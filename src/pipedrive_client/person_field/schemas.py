from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFieldsQuery(ModelBase):
    ids: list[int]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldsQuery(ModelBase):
    include_fields: (
        list[
            Literal[
                "ui_visibility",
                "important_fields",
                "required_fields",
            ]
        ]
        | None
    ) = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldRequestOptionsItem(ModelBase):
    label: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldRequestUiVisibilityShowInAddDealDialog(ModelBase):
    show: bool | None = None
    order: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldRequestUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    show_in_add_deal_dialog: AddPersonFieldRequestUiVisibilityShowInAddDealDialog | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldRequestImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldRequestRequiredFields(ModelBase):
    enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddPersonFieldRequest(ModelBase):
    field_name: str
    field_type: Literal[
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
    options: list[AddPersonFieldRequestOptionsItem] | None = None
    ui_visibility: AddPersonFieldRequestUiVisibility | None = None
    important_fields: AddPersonFieldRequestImportantFields | None = None
    required_fields: AddPersonFieldRequestRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPersonFieldQuery(ModelBase):
    include_fields: (
        list[
            Literal[
                "ui_visibility",
                "important_fields",
                "required_fields",
            ]
        ]
        | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdatePersonFieldRequest(ModelBase):
    field_name: str | None = None
    ui_visibility: AddPersonFieldRequestUiVisibility | None = None
    important_fields: AddPersonFieldRequestImportantFields | None = None
    required_fields: AddPersonFieldRequestRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeletePersonFieldOptionsRequestItem(ModelBase):
    id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdatePersonFieldOptionsRequestItem(ModelBase):
    id: int
    label: str
