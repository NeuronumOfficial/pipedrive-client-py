from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPermissionSetsQuery(ModelBase):
    app: (
        Literal[
            "sales",
            "projects",
            "campaigns",
            "global",
            "account_settings",
            "partnership",
            "nova",
        ]
        | None
    ) = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetPermissionSetAssignmentsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
