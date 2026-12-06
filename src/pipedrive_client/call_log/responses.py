import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class ResponseCallLogObject(ModelBase):
    user_id: int | None = None
    activity_id: int | None = None
    subject: str | None = None
    duration: str | None = None
    outcome: str | None = None
    from_phone_number: str | None = None
    to_phone_number: str | None = None
    start_time: str | None = None
    end_time: str | None = None
    person_id: int | None = None
    org_id: int | None = None
    deal_id: int | None = None
    lead_id: str | None = None
    note: str | None = None
    id: str | None = None
    has_recording: bool | None = None
    company_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddCallLogResponse(ModelBase):
    success: bool | None = None
    data: ResponseCallLogObject | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserCallLogsResponseAdditionalDataPagination(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserCallLogsResponseAdditionalData(ModelBase):
    pagination: GetUserCallLogsResponseAdditionalDataPagination | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserCallLogsResponse(ModelBase):
    success: bool | None = None
    data: tuple[ResponseCallLogObject, ...] | None = None
    additional_data: GetUserCallLogsResponseAdditionalData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteCallLogResponse(ModelBase):
    success: bool | None = None


GetCallLogResponse = AddCallLogResponse


AddCallLogAudioFileResponse = DeleteCallLogResponse
