import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class LeadLabel(ModelBase):
    id: str | None = None
    name: str | None = None
    color: str | None = None
    add_time: str | None = None
    update_time: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetLeadLabelsResponse(ModelBase):
    success: bool | None = None
    data: tuple[LeadLabel, ...] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddLeadLabelResponse(ModelBase):
    success: bool | None = None
    data: LeadLabel | None = None


UpdateLeadLabelResponse = AddLeadLabelResponse


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteLeadLabelResponseData(ModelBase):
    id: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteLeadLabelResponse(ModelBase):
    success: bool | None = None
    data: DeleteLeadLabelResponseData | None = None
