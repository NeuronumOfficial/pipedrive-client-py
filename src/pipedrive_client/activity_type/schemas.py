from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddActivityTypeRequest(ModelBase):
    name: str
    icon_key: (
        Literal[
            "task",
            "email",
            "meeting",
            "deadline",
            "call",
            "lunch",
            "calendar",
            "downarrow",
            "document",
            "smartphone",
            "camera",
            "scissors",
            "cogs",
            "bubble",
            "uparrow",
            "checkbox",
            "signpost",
            "shuffle",
            "addressbook",
            "linegraph",
            "picture",
            "car",
            "world",
            "search",
            "clip",
            "sound",
            "brush",
            "key",
            "padlock",
            "pricetag",
            "suitcase",
            "finish",
            "plane",
            "loop",
            "wifi",
            "truck",
            "cart",
            "bulb",
            "bell",
            "presentation",
        ]
    )
    color: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateActivityTypeRequest(ModelBase):
    name: str | None = None
    icon_key: (
        Literal[
            "task",
            "email",
            "meeting",
            "deadline",
            "call",
            "lunch",
            "calendar",
            "downarrow",
            "document",
            "smartphone",
            "camera",
            "scissors",
            "cogs",
            "bubble",
            "uparrow",
            "checkbox",
            "signpost",
            "shuffle",
            "addressbook",
            "linegraph",
            "picture",
            "car",
            "world",
            "search",
            "clip",
            "sound",
            "brush",
            "key",
            "padlock",
            "pricetag",
            "suitcase",
            "finish",
            "plane",
            "loop",
            "wifi",
            "truck",
            "cart",
            "bulb",
            "bell",
            "presentation",
        ] | None
    ) = None
    color: str | None = None
    order_nr: int | None = None
