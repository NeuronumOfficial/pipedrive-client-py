from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddLeadLabelRequest(ModelBase):
    name: str
    color: (
        Literal[
            "blue",
            "brown",
            "dark-gray",
            "gray",
            "green",
            "orange",
            "pink",
            "purple",
            "red",
            "yellow",
        ]
    )


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateLeadLabelRequest(ModelBase):
    name: str | None = None
    color: (
        Literal[
            "blue",
            "brown",
            "dark-gray",
            "gray",
            "green",
            "orange",
            "pink",
            "purple",
            "red",
            "yellow",
        ] | None
    ) = None
