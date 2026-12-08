from typing import Any, Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFiltersQuery(ModelBase):
    ids: list[int]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFiltersQuery(ModelBase):
    type: (
        Literal[
            "deals",
            "leads",
            "org",
            "people",
            "products",
            "activity",
            "projects",
        ]
        | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddFilterQuery(ModelBase):
    include_field_code: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddFilterRequest(ModelBase):
    name: str
    conditions: dict[str, Any]
    type: Literal["deals", "leads", "org", "people", "products", "activity", "projects"]


GetFilterQuery = AddFilterQuery


UpdateFilterQuery = AddFilterQuery


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateFilterRequest(ModelBase):
    conditions: dict[str, Any]
    name: str | None = None
