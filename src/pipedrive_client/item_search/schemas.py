from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchItemQuery(ModelBase):
    term: str
    item_types: (
        list[
            Literal[
                "deal",
                "person",
                "organization",
                "product",
                "lead",
                "file",
                "mail_attachment",
                "project",
            ]
        ]
        | None
    ) = None
    fields: (
        list[
            Literal[
                "address",
                "code",
                "custom_fields",
                "email",
                "name",
                "notes",
                "phone",
                "title",
                "description",
            ]
        ]
        | None
    ) = None
    search_for_related_items: bool | None = None
    exact_match: bool | None = None
    include_fields: list[Literal["deal.cc_email", "person.picture", "product.price"]] | None = None
    limit: int | None = None
    cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchItemByFieldQuery(ModelBase):
    term: str
    entity_type: Literal["deal", "lead", "person", "organization", "product", "project"]
    field: str
    match: Literal["exact", "beginning", "middle"] | None = None
    limit: int | None = None
    cursor: str | None = None
