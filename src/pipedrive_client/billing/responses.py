from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetCompanyAddonsResponse(ModelBase):
    success: bool | None = None
    data: tuple[dict[str, Any], ...] | None = None
