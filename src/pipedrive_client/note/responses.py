import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class NoteDeal(ModelBase):
    title: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class NoteOrganization(ModelBase):
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class NoteUser(ModelBase):
    email: str | None = None
    icon_url: str | None = None
    is_you: bool | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Note(ModelBase):
    id: int | None = None
    active_flag: bool | None = None
    add_time: str | None = None
    content: str | None = None
    deal: NoteDeal | None = None
    lead_id: str | None = None
    deal_id: int | None = None
    last_update_user_id: int | None = None
    org_id: int | None = None
    organization: NoteOrganization | None = None
    person: NoteOrganization | None = None
    person_id: int | None = None
    project_id: int | None = None
    project: NoteDeal | None = None
    task_id: int | None = None
    task: NoteDeal | None = None
    pinned_to_deal_flag: bool | None = None
    pinned_to_organization_flag: bool | None = None
    pinned_to_person_flag: bool | None = None
    pinned_to_project_flag: bool | None = None
    pinned_to_task_flag: bool | None = None
    update_time: str | None = None
    user: NoteUser | None = None
    user_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AdditionalData(ModelBase):
    next_start: int | None = None
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNotesResponseAdditionalData(ModelBase):
    pagination: AdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNotesResponse(ModelBase):
    success: bool | None = None
    data: tuple[Note, ...] | None = None
    additional_data: GetNotesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddNoteResponse(ModelBase):
    success: bool | None = None
    data: Note | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteNoteResponse(ModelBase):
    success: bool | None = None
    data: bool | None = None


GetNoteResponse = AddNoteResponse


UpdateNoteResponse = AddNoteResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class Comment(ModelBase):
    uuid: str | None = None
    active_flag: bool | None = None
    add_time: str | None = None
    update_time: str | None = None
    content: str | None = None
    object_id: str | None = None
    object_type: str | None = None
    user_id: int | None = None
    updater_id: int | None = None
    company_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetNoteCommentsResponse(ModelBase):
    success: bool | None = None
    data: tuple[Comment, ...] | None = None
    additional_data: GetNotesResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddNoteCommentResponse(ModelBase):
    success: bool | None = None
    data: Comment | None = None


GetCommentResponse = AddNoteCommentResponse


UpdateCommentForNoteResponse = AddNoteCommentResponse


DeleteCommentResponse = DeleteNoteResponse
