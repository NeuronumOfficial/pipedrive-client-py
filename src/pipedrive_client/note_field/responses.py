import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNoteFieldsResponseDataItemOptionsItem(ModelBase):
    id: int | None = None
    label: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNoteFieldsResponseDataItem(ModelBase):
    id: int | None = None
    key: str | None = None
    name: str | None = None
    field_type: str | None = None
    active_flag: bool | None = None
    edit_flag: bool | None = None
    bulk_edit_allowed: bool | None = None
    mandatory_flag: bool | None = None
    options: tuple[GetNoteFieldsResponseDataItemOptionsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNoteFieldsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNoteFieldsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetNoteFieldsResponseDataItem, ...] | None = None
    additional_data: GetNoteFieldsResponseAdditionalData | None = None
