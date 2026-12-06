from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailMessageQuery(ModelBase):
    include_body: Literal[0, 1] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailThreadsQuery(ModelBase):
    folder: Literal["inbox", "drafts", "sent", "archive"]
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateMailThreadDetailsRequest(ModelBase):
    deal_id: int | None = None
    lead_id: str | None = None
    shared_flag: Literal[0, 1] | None = None
    read_flag: Literal[0, 1] | None = None
    archived_flag: Literal[0, 1] | None = None
