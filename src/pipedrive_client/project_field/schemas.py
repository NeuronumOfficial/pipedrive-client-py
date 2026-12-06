from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProjectFieldsQuery(ModelBase):
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldRequestOptionsItem(ModelBase):
    label: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldRequestUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldRequestImportantFields(ModelBase):
    enabled: bool | None = None
    stage_ids: list[int] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldRequestRequiredFields(ModelBase):
    enabled: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProjectFieldRequest(ModelBase):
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
    options: list[AddProjectFieldRequestOptionsItem] | None = None
    ui_visibility: AddProjectFieldRequestUiVisibility | None = None
    important_fields: AddProjectFieldRequestImportantFields | None = None
    required_fields: AddProjectFieldRequestRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProjectFieldRequest(ModelBase):
    field_name: str | None = None
    ui_visibility: AddProjectFieldRequestUiVisibility | None = None
    important_fields: AddProjectFieldRequestImportantFields | None = None
    required_fields: AddProjectFieldRequestRequiredFields | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProjectFieldOptionsRequestItem(ModelBase):
    id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProjectFieldOptionsRequestItem(ModelBase):
    id: int
    label: str
