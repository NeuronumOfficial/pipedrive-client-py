from typing import Literal

import attr

from pipedrive_client.base_schema import FileContent, ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddCallLogRequest(ModelBase):
    outcome: (
        Literal[
            "connected",
            "no_answer",
            "left_message",
            "left_voicemail",
            "wrong_number",
            "busy",
        ]
    )
    to_phone_number: str
    start_time: str
    end_time: str
    user_id: int | None = None
    activity_id: int | None = None
    subject: str | None = None
    duration: str | None = None
    from_phone_number: str | None = None
    person_id: int | None = None
    org_id: int | None = None
    deal_id: int | None = None
    lead_id: str | None = None
    note: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetUserCallLogsQuery(ModelBase):
    start: int | None = None
    limit: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddCallLogAudioFileRequest(ModelBase):
    file: FileContent
