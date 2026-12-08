import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class BaseWebhook(ModelBase):
    id: int | None = None
    company_id: int | None = None
    owner_id: int | None = None
    user_id: int | None = None
    event_action: str | None = None
    event_object: str | None = None
    subscription_url: str | None = None
    version: str | None = None
    is_active: float | None = None
    add_time: str | None = None
    remove_time: str | None = None
    type: str | None = None
    http_auth_user: str | None = None
    http_auth_password: str | None = None
    remove_reason: str | None = None
    last_delivery_time: str | None = None
    last_http_status: int | None = None
    admin_id: int | None = None
    name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetWebhooksResponse(ModelBase):
    success: bool | None = None
    status: str | None = None
    data: tuple[BaseWebhook, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddWebhookResponse(ModelBase):
    success: bool | None = None
    status: str | None = None
    data: BaseWebhook | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteWebhookResponse(ModelBase):
    success: bool | None = None
    status: str | None = None
