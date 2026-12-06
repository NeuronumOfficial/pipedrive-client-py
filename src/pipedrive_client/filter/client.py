import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.filter import responses as r
from pipedrive_client.filter import schemas as s


class PipedriveFilterClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/filters", method="DELETE")
    def delete_filters(
        self, request: httpx.Request, /, query: s.DeleteFiltersQuery
    ) -> r.DeleteFiltersResponse:
        return self._send(request, r.DeleteFiltersResponse, query=query)

    @apiendpoint(url="/api/v1/filters", method="GET")
    def get_filters(
        self, request: httpx.Request, /, *, query: s.GetFiltersQuery | None = None
    ) -> r.GetFiltersResponse:
        return self._send(request, r.GetFiltersResponse, query=query)

    @apiendpoint(url="/api/v1/filters", method="POST")
    def add_filter(
        self,
        request: httpx.Request,
        /,
        data: s.AddFilterRequest,
        *,
        query: s.AddFilterQuery | None = None,
    ) -> r.AddFilterResponse:
        return self._send(request, r.AddFilterResponse, query=query, body=data)

    @apiendpoint(url="/api/v1/filters/helpers", method="GET")
    def get_filter_helpers(self, request: httpx.Request, /) -> r.GetFilterHelpersResponse:
        return self._send(request, r.GetFilterHelpersResponse)

    @apiendpoint(url="/api/v1/filters/{id}", method="DELETE")
    def delete_filter(self, request: httpx.Request, /, id: int) -> r.DeleteFilterResponse:
        return self._send(request, r.DeleteFilterResponse)

    @apiendpoint(url="/api/v1/filters/{id}", method="GET")
    def get_filter(
        self, request: httpx.Request, /, id: int, *, query: s.GetFilterQuery | None = None
    ) -> r.GetFilterResponse:
        return self._send(request, r.GetFilterResponse, query=query)

    @apiendpoint(url="/api/v1/filters/{id}", method="PUT")
    def update_filter(
        self,
        request: httpx.Request,
        /,
        id: int,
        data: s.UpdateFilterRequest,
        *,
        query: s.UpdateFilterQuery | None = None,
    ) -> r.UpdateFilterResponse:
        return self._send(request, r.UpdateFilterResponse, query=query, body=data)
