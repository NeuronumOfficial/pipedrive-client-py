import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddChannelResponseData(ModelBase):
    id: str | None = None
    name: str | None = None
    avatar_url: str | None = None
    provider_channel_id: str | None = None
    marketplace_client_id: str | None = None
    pd_company_id: int | None = None
    pd_user_id: int | None = None
    created_at: str | None = None
    provider_type: str | None = None
    template_support: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddChannelResponse(ModelBase):
    success: bool | None = None
    data: AddChannelResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteChannelResponse(ModelBase):
    success: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ReceiveMessageResponseDataAttachmentsItem(ModelBase):
    id: str | None = None
    type: str | None = None
    name: str | None = None
    size: float | None = None
    url: str | None = None
    preview_url: str | None = None
    link_expires: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ReceiveMessageResponseData(ModelBase):
    id: str | None = None
    channel_id: str | None = None
    sender_id: str | None = None
    conversation_id: str | None = None
    message: str | None = None
    status: str | None = None
    created_at: str | None = None
    reply_by: str | None = None
    conversation_link: str | None = None
    attachments: tuple[ReceiveMessageResponseDataAttachmentsItem, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ReceiveMessageResponse(ModelBase):
    success: bool | None = None
    data: ReceiveMessageResponseData | None = None


DeleteConversationResponse = DeleteChannelResponse
