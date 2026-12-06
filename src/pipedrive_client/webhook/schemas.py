from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddWebhookRequest(ModelBase):
    subscription_url: str
    event_action: Literal["create", "change", "delete", "*"]
    event_object: (
        Literal[
            "activity",
            "deal",
            "lead",
            "note",
            "organization",
            "person",
            "pipeline",
            "product",
            "stage",
            "user",
            "*",
        ]
    )
    name: str
    user_id: int | None = None
    http_auth_user: str | None = None
    http_auth_password: str | None = None
    version: Literal["1.0", "2.0"] | None = None
