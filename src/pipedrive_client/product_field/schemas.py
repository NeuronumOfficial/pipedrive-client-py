from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFieldsQuery(ModelBase):
    ids: list[int]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldsQuery(ModelBase):
    include_fields: list[Literal["ui_visibility"]] | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFieldRequestOptionsItem(ModelBase):
    label: str


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFieldRequestUiVisibility(ModelBase):
    add_visible_flag: bool | None = None
    details_visible_flag: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddProductFieldRequest(ModelBase):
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
    options: list[AddProductFieldRequestOptionsItem] | None = None
    ui_visibility: AddProductFieldRequestUiVisibility | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetProductFieldQuery(ModelBase):
    include_fields: list[Literal["ui_visibility"]] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProductFieldRequest(ModelBase):
    field_name: str | None = None
    ui_visibility: AddProductFieldRequestUiVisibility | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteProductFieldOptionsRequestItem(ModelBase):
    id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateProductFieldOptionsRequestItem(ModelBase):
    id: int
    label: str
