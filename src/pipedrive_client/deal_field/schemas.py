from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealFieldsQuery(ModelBase):
    ids: list[int]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldsQuery(ModelBase):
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
class AddDealFieldRequestOptionsItem(ModelBase):
    label: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldRequestUiVisibilityShowInPipelines(ModelBase):
    show_in_all: bool | None = None
    pipeline_ids: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldRequestUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None
    projects_detail_visible_flag: bool | None = None
    show_in_pipelines: AddDealFieldRequestUiVisibilityShowInPipelines | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldRequestImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldRequestRequiredFields(ModelBase):
    enabled: bool | None = None
    stage_ids: list[int] | None = None
    statuses: dict[str, list[Literal["won", "lost"]]] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddDealFieldRequest(ModelBase):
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
    options: list[AddDealFieldRequestOptionsItem] | None = None
    ui_visibility: AddDealFieldRequestUiVisibility | None = None
    important_fields: AddDealFieldRequestImportantFields | None = None
    required_fields: AddDealFieldRequestRequiredFields | None = None
    description: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetDealFieldQuery(ModelBase):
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
class UpdateDealFieldRequest(ModelBase):
    field_name: str | None = None
    ui_visibility: AddDealFieldRequestUiVisibility | None = None
    important_fields: AddDealFieldRequestImportantFields | None = None
    required_fields: AddDealFieldRequestRequiredFields | None = None
    description: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteDealFieldOptionsRequestItem(ModelBase):
    id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateDealFieldOptionsRequestItem(ModelBase):
    id: int
    label: str
