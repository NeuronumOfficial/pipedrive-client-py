from typing import Literal

import attr

from pipedrive_client.base_schema import FileContent, ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFilesQuery(ModelBase):
    start: int | None = None
    limit: int | None = None
    sort: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddFileRequest(ModelBase):
    file: FileContent
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    product_id: int | None = None
    activity_id: int | None = None
    lead_id: str | None = None
    project_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddFileAndLinkItRequest(ModelBase):
    file_type: Literal["gdoc", "gslides", "gsheet", "gform", "gdraw"]
    title: str
    item_type: Literal["deal", "organization", "person"]
    item_id: int
    remote_location: Literal["googledrive"]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LinkFileToItemRequest(ModelBase):
    item_type: Literal["deal", "organization", "person"]
    item_id: int
    remote_id: str
    remote_location: Literal["googledrive"]


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateFileRequest(ModelBase):
    name: str | None = None
    description: str | None = None
