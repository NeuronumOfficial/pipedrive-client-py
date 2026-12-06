from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ItemSearchItem(ModelBase):
    result_score: float | None = None
    item: dict[str, Any] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchItemResponseData(ModelBase):
    items: tuple[ItemSearchItem, ...] | None = None
    related_items: tuple[ItemSearchItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchItemResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchItemResponse(ModelBase):
    success: bool | None = None
    data: SearchItemResponseData | None = None
    additional_data: SearchItemResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class SearchItemByFieldResponse(ModelBase):
    success: bool | None = None
    data: tuple[ItemSearchItem, ...] | None = None
    additional_data: SearchItemResponseAdditionalData | None = None
