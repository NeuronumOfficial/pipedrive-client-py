from typing import Any

import attr

from pipedrive_client.base_schema import ModelBase, register_renames


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailMessageDataFromItem(ModelBase):
    id: int | None = None
    email_address: str | None = None
    name: str | None = None
    linked_person_id: int | None = None
    linked_person_name: str | None = None
    mail_message_party_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailMessageData(ModelBase):
    id: int | None = None
    from_: tuple[MailMessageDataFromItem, ...] | None = None
    to: tuple[MailMessageDataFromItem, ...] | None = None
    cc: tuple[MailMessageDataFromItem, ...] | None = None
    bcc: tuple[MailMessageDataFromItem, ...] | None = None
    body_url: str | None = None
    body: str | None = None
    account_id: str | None = None
    user_id: int | None = None
    mail_thread_id: int | None = None
    subject: str | None = None
    snippet: str | None = None
    mail_tracking_status: str | None = None
    mail_link_tracking_enabled_flag: float | None = None
    read_flag: float | None = None
    draft: str | None = None
    draft_flag: float | None = None
    synced_flag: float | None = None
    deleted_flag: float | None = None
    has_body_flag: float | None = None
    sent_flag: float | None = None
    sent_from_pipedrive_flag: float | None = None
    smart_bcc_flag: float | None = None
    message_time: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    has_attachments_flag: float | None = None
    has_inline_attachments_flag: float | None = None
    has_real_attachments_flag: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailMessageResponse(ModelBase):
    success: bool | None = None
    statusCode: int | None = None
    statusText: str | None = None
    service: str | None = None
    data: MailMessageData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailThreadPartiesToItem(ModelBase):
    id: int | None = None
    name: str | None = None
    latest_sent: bool | None = None
    email_address: str | None = None
    message_time: float | None = None
    linked_person_id: int | None = None
    linked_person_name: str | None = None
    mail_message_party_id: int | None = None
    linked_organization_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailThreadParties(ModelBase):
    to: tuple[MailThreadPartiesToItem, ...] | None = None
    from_: tuple[MailThreadPartiesToItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class MailThread(ModelBase):
    id: int | None = None
    account_id: str | None = None
    user_id: int | None = None
    subject: str | None = None
    snippet: str | None = None
    read_flag: float | None = None
    mail_tracking_status: str | None = None
    has_attachments_flag: float | None = None
    has_inline_attachments_flag: float | None = None
    has_real_attachments_flag: float | None = None
    deleted_flag: float | None = None
    synced_flag: float | None = None
    smart_bcc_flag: float | None = None
    mail_link_tracking_enabled_flag: float | None = None
    parties: MailThreadParties | None = None
    drafts_parties: tuple[dict[str, Any], ...] | None = None
    folders: tuple[str, ...] | None = None
    version: float | None = None
    snippet_draft: str | None = None
    snippet_sent: str | None = None
    message_count: int | None = None
    has_draft_flag: float | None = None
    has_sent_flag: float | None = None
    archived_flag: int | None = None
    shared_flag: float | None = None
    external_deleted_flag: float | None = None
    first_message_to_me_flag: float | None = None
    last_message_timestamp: str | None = None
    first_message_timestamp: str | None = None
    last_message_sent_timestamp: str | None = None
    last_message_received_timestamp: str | None = None
    add_time: str | None = None
    update_time: str | None = None
    deal_id: int | None = None
    deal_status: str | None = None
    lead_id: str | None = None
    all_messages_sent_flag: float | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailThreadsResponse(ModelBase):
    success: bool | None = None
    data: tuple[MailThread, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteMailThreadResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteMailThreadResponse(ModelBase):
    success: bool | None = None
    data: DeleteMailThreadResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailThreadResponse(ModelBase):
    success: bool | None = None
    data: MailThread | None = None


UpdateMailThreadDetailsResponse = GetMailThreadResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailThreadMessagesResponseDataItem(ModelBase):
    id: int | None = None
    account_id: str | None = None
    user_id: int | None = None
    subject: str | None = None
    snippet: str | None = None
    read_flag: float | None = None
    mail_tracking_status: str | None = None
    has_attachments_flag: float | None = None
    has_inline_attachments_flag: float | None = None
    has_real_attachments_flag: float | None = None
    deleted_flag: float | None = None
    synced_flag: float | None = None
    smart_bcc_flag: float | None = None
    mail_link_tracking_enabled_flag: float | None = None
    from_: tuple[MailThreadPartiesToItem, ...] | None = None
    to: tuple[MailThreadPartiesToItem, ...] | None = None
    cc: tuple[MailThreadPartiesToItem, ...] | None = None
    bcc: tuple[MailThreadPartiesToItem, ...] | None = None
    body_url: str | None = None
    mail_thread_id: int | None = None
    draft: str | None = None
    has_body_flag: float | None = None
    sent_flag: float | None = None
    sent_from_pipedrive_flag: float | None = None
    message_time: str | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetMailThreadMessagesResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetMailThreadMessagesResponseDataItem, ...] | None = None


register_renames(MailMessageData, from_="from")
register_renames(MailThreadParties, from_="from")
register_renames(GetMailThreadMessagesResponseDataItem, from_="from")
