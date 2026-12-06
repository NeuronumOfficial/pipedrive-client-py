from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddChannelRequest(ModelBase):
    name: str
    provider_channel_id: str
    avatar_url: str | None = None
    template_support: bool | None = None
    provider_type: Literal["facebook", "whatsapp", "other"] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ReceiveMessageRequestAttachmentsItem(ModelBase):
    id: str
    type: str
    url: str
    name: str | None = None
    size: float | None = None
    preview_url: str | None = None
    link_expires: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ReceiveMessageRequest(ModelBase):
    id: str
    channel_id: str
    sender_id: str
    conversation_id: str
    message: str
    status: Literal["sent", "delivered", "read", "failed"]
    created_at: str
    reply_by: str | None = None
    conversation_link: str | None = None
    attachments: list[ReceiveMessageRequestAttachmentsItem] | None = None
