import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFilesResponseDataItem(ModelBase):
    id: int | None = None
    user_id: int | None = None
    deal_id: int | None = None
    person_id: int | None = None
    org_id: int | None = None
    product_id: int | None = None
    activity_id: int | None = None
    lead_id: str | None = None
    project_id: int | None = None
    add_time: str | None = None
    update_time: str | None = None
    file_name: str | None = None
    file_size: int | None = None
    active_flag: bool | None = None
    inline_flag: bool | None = None
    remote_location: str | None = None
    remote_id: str | None = None
    cid: str | None = None
    s3_bucket: str | None = None
    mail_message_id: str | None = None
    mail_template_id: str | None = None
    deal_name: str | None = None
    person_name: str | None = None
    org_name: str | None = None
    product_name: str | None = None
    lead_name: str | None = None
    project_name: str | None = None
    url: str | None = None
    name: str | None = None
    description: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PaginationDetails(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None
    next_start: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFilesResponseAdditionalData(ModelBase):
    pagination: PaginationDetails | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetFilesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetFilesResponseDataItem, ...] | None = None
    additional_data: GetFilesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddFileResponse(ModelBase):
    success: bool | None = None
    data: GetFilesResponseDataItem | None = None


AddFileAndLinkItResponse = AddFileResponse


LinkFileToItemResponse = AddFileResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFileResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteFileResponse(ModelBase):
    success: bool | None = None
    data: DeleteFileResponseData | None = None


GetFileResponse = AddFileResponse


UpdateFileResponse = AddFileResponse
