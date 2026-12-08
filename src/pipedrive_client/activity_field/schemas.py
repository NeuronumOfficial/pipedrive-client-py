from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldsQuery(ModelBase):
    include_fields: (
        list[
            Literal[
                "ui_visibility",
                "required_on_creation",
                "required_on_completion",
            ]
        ]
        | None
    ) = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetActivityFieldQuery(ModelBase):
    include_fields: (
        list[
            Literal[
                "ui_visibility",
                "required_on_creation",
                "required_on_completion",
            ]
        ]
        | None
    ) = None
