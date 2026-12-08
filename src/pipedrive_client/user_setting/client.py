import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.user_setting import responses as r


class PipedriveUserSettingClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/userSettings", method="GET")
    def get_user_settings(self, request: httpx.Request, /) -> r.GetUserSettingsResponse:
        return self._send(request, r.GetUserSettingsResponse)
