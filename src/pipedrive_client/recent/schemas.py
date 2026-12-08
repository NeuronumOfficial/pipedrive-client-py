from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetRecentsQuery(ModelBase):
    since_timestamp: str
    items: (
        Literal[
            "activity",
            "activityType",
            "deal",
            "file",
            "filter",
            "note",
            "person",
            "organization",
            "pipeline",
            "product",
            "stage",
            "user",
        ]
        | None
    ) = None
    start: int | None = None
    limit: int | None = None
