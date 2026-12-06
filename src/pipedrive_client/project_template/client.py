import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.project_template import responses as r
from pipedrive_client.project_template import schemas as s


class PipedriveProjectTemplateClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v2/projectTemplates", method="GET")
    def get_project_templates(
        self, request: httpx.Request, /, *, query: s.GetProjectTemplatesQuery | None = None
    ) -> r.GetProjectTemplatesResponse:
        return self._send(request, r.GetProjectTemplatesResponse, query=query)

    @apiendpoint(url="/api/v2/projectTemplates/{id}", method="GET")
    def get_project_template(
        self, request: httpx.Request, /, id: int
    ) -> r.GetProjectTemplateResponse:
        return self._send(request, r.GetProjectTemplateResponse)
