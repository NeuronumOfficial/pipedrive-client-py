import logging
from typing import Any, Generic, Self, TypeVar, overload

import httpx

from pipedrive_client.activity.client import PipedriveActivityClient
from pipedrive_client.activity_field.client import PipedriveActivityFieldClient
from pipedrive_client.activity_type.client import PipedriveActivityTypeClient
from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.base_schema import Logger
from pipedrive_client.billing.client import PipedriveBillingClient
from pipedrive_client.call_log.client import PipedriveCallLogClient
from pipedrive_client.channel.client import PipedriveChannelClient
from pipedrive_client.currency.client import PipedriveCurrencyClient
from pipedrive_client.deal.client import PipedriveDealClient
from pipedrive_client.deal_field.client import PipedriveDealFieldClient
from pipedrive_client.deal_installment.client import PipedriveDealInstallmentClient
from pipedrive_client.deal_product.client import PipedriveDealProductClient
from pipedrive_client.file.client import PipedriveFileClient
from pipedrive_client.filter.client import PipedriveFilterClient
from pipedrive_client.goal.client import PipedriveGoalClient
from pipedrive_client.item_search.client import PipedriveItemSearchClient
from pipedrive_client.lead.client import PipedriveLeadClient
from pipedrive_client.lead_field.client import PipedriveLeadFieldClient
from pipedrive_client.lead_label.client import PipedriveLeadLabelClient
from pipedrive_client.lead_source.client import PipedriveLeadSourceClient
from pipedrive_client.legacy_team.client import PipedriveLegacyTeamClient
from pipedrive_client.mailbox.client import PipedriveMailboxClient
from pipedrive_client.meeting.client import PipedriveMeetingClient
from pipedrive_client.note.client import PipedriveNoteClient
from pipedrive_client.note_field.client import PipedriveNoteFieldClient
from pipedrive_client.organization.client import PipedriveOrganizationClient
from pipedrive_client.organization_field.client import PipedriveOrganizationFieldClient
from pipedrive_client.organization_relationship.client import (
    PipedriveOrganizationRelationshipClient,
)
from pipedrive_client.permission_set.client import PipedrivePermissionSetClient
from pipedrive_client.person.client import PipedrivePersonClient
from pipedrive_client.person_field.client import PipedrivePersonFieldClient
from pipedrive_client.pipeline.client import PipedrivePipelineClient
from pipedrive_client.product.client import PipedriveProductClient
from pipedrive_client.product_field.client import PipedriveProductFieldClient
from pipedrive_client.project.client import PipedriveProjectClient
from pipedrive_client.project_board.client import PipedriveProjectBoardClient
from pipedrive_client.project_field.client import PipedriveProjectFieldClient
from pipedrive_client.project_phase.client import PipedriveProjectPhaseClient
from pipedrive_client.project_template.client import PipedriveProjectTemplateClient
from pipedrive_client.recent.client import PipedriveRecentClient
from pipedrive_client.role.client import PipedriveRoleClient
from pipedrive_client.stage.client import PipedriveStageClient
from pipedrive_client.task.client import PipedriveTaskClient
from pipedrive_client.user.client import PipedriveUserClient
from pipedrive_client.user_connection.client import PipedriveUserConnectionClient
from pipedrive_client.user_setting.client import PipedriveUserSettingClient
from pipedrive_client.webhook.client import PipedriveWebhookClient

C = TypeVar("C", bound=PipedriveResourceClient)


class _Resource(Generic[C]):
    def __init__(self, client_type: type[C]) -> None:
        self._client_type = client_type
        self._name = client_type.__name__

    def __set_name__(self, owner: type, name: str) -> None:
        self._name = name

    @overload
    def __get__(self, obj: None, owner: Any) -> "_Resource[C]": ...

    @overload
    def __get__(self, obj: "PipedriveClient", owner: Any) -> C: ...

    def __get__(self, obj: "PipedriveClient | None", owner: Any) -> "C | _Resource[C]":
        if obj is None:
            return self
        if obj._httpx_client is None:
            raise RuntimeError("PipedriveClient must be used inside a with block")
        client = obj._resources.get(self._name)
        if not isinstance(client, self._client_type):
            client = self._client_type(obj._httpx_client, obj._logger)
            obj._resources[self._name] = client
        return client


class PipedriveClient:
    deal = _Resource(PipedriveDealClient)
    activity = _Resource(PipedriveActivityClient)
    activity_field = _Resource(PipedriveActivityFieldClient)
    activity_type = _Resource(PipedriveActivityTypeClient)
    billing = _Resource(PipedriveBillingClient)
    call_log = _Resource(PipedriveCallLogClient)
    channel = _Resource(PipedriveChannelClient)
    currency = _Resource(PipedriveCurrencyClient)
    deal_field = _Resource(PipedriveDealFieldClient)
    deal_installment = _Resource(PipedriveDealInstallmentClient)
    deal_product = _Resource(PipedriveDealProductClient)
    file = _Resource(PipedriveFileClient)
    filter = _Resource(PipedriveFilterClient)
    goal = _Resource(PipedriveGoalClient)
    item_search = _Resource(PipedriveItemSearchClient)
    lead = _Resource(PipedriveLeadClient)
    lead_field = _Resource(PipedriveLeadFieldClient)
    lead_label = _Resource(PipedriveLeadLabelClient)
    lead_source = _Resource(PipedriveLeadSourceClient)
    legacy_team = _Resource(PipedriveLegacyTeamClient)
    mailbox = _Resource(PipedriveMailboxClient)
    meeting = _Resource(PipedriveMeetingClient)
    note = _Resource(PipedriveNoteClient)
    note_field = _Resource(PipedriveNoteFieldClient)
    organization = _Resource(PipedriveOrganizationClient)
    organization_field = _Resource(PipedriveOrganizationFieldClient)
    organization_relationship = _Resource(PipedriveOrganizationRelationshipClient)
    permission_set = _Resource(PipedrivePermissionSetClient)
    person = _Resource(PipedrivePersonClient)
    person_field = _Resource(PipedrivePersonFieldClient)
    pipeline = _Resource(PipedrivePipelineClient)
    product = _Resource(PipedriveProductClient)
    product_field = _Resource(PipedriveProductFieldClient)
    project = _Resource(PipedriveProjectClient)
    project_board = _Resource(PipedriveProjectBoardClient)
    project_field = _Resource(PipedriveProjectFieldClient)
    project_phase = _Resource(PipedriveProjectPhaseClient)
    project_template = _Resource(PipedriveProjectTemplateClient)
    recent = _Resource(PipedriveRecentClient)
    role = _Resource(PipedriveRoleClient)
    stage = _Resource(PipedriveStageClient)
    task = _Resource(PipedriveTaskClient)
    user = _Resource(PipedriveUserClient)
    user_connection = _Resource(PipedriveUserConnectionClient)
    user_setting = _Resource(PipedriveUserSettingClient)
    webhook = _Resource(PipedriveWebhookClient)

    def __init__(self, base_url: str, api_key: str, logger: Logger | None = None):
        self._base_url = base_url.rstrip("/")
        self._api_key = api_key
        self._logger = logger or logging.getLogger(__name__)
        self._httpx_client: httpx.Client | None = None
        self._resources: dict[str, PipedriveResourceClient] = {}

    def __enter__(self) -> Self:
        if self._httpx_client is not None:
            raise RuntimeError("PipedriveClient is already open")
        self._httpx_client = httpx.Client(
            base_url=self._base_url, headers={"X-API-TOKEN": self._api_key}
        )
        return self

    def __exit__(self, *_exc_info: object) -> None:
        if self._httpx_client is not None:
            self._httpx_client.close()
            self._httpx_client = None
            self._resources = {}
