import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetInstallmentsResponseDataItem(ModelBase):
    id: int | None = None
    amount: float | None = None
    billing_date: str | None = None
    description: str | None = None
    deal_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetInstallmentsResponseAdditionalData(ModelBase):
    next_cursor: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetInstallmentsResponse(ModelBase):
    success: bool | None = None
    data: tuple[GetInstallmentsResponseDataItem, ...] | None = None
    additional_data: GetInstallmentsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class PostInstallmentResponse(ModelBase):
    success: bool | None = None
    data: GetInstallmentsResponseDataItem | None = None


UpdateInstallmentResponse = PostInstallmentResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteInstallmentResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteInstallmentResponse(ModelBase):
    success: bool | None = None
    data: DeleteInstallmentResponseData | None = None
