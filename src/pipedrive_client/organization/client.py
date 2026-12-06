import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.organization import responses as r
from pipedrive_client.organization import schemas as s


class PipedriveOrganizationClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/organizations/{id}/changelog", method="GET")
    def get_organization_changelog(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationChangelogQuery | None = None,
    ) -> r.GetOrganizationChangelogResponse:
        return self._send(request, r.GetOrganizationChangelogResponse, query=query)

    @apiendpoint(url="/api/v1/organizations/{id}/files", method="GET")
    def get_organization_files(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationFilesQuery | None = None,
    ) -> r.GetOrganizationFilesResponse:
        return self._send(request, r.GetOrganizationFilesResponse, query=query)

    @apiendpoint(url="/api/v1/organizations/{id}/flow", method="GET")
    def get_organization_updates(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationUpdatesQuery | None = None,
    ) -> r.GetOrganizationUpdatesResponse:
        return self._send(request, r.GetOrganizationUpdatesResponse, query=query)

    @apiendpoint(url="/api/v1/organizations/{id}/mailMessages", method="GET")
    def get_organization_mail_messages(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationMailMessagesQuery | None = None,
    ) -> r.GetOrganizationMailMessagesResponse:
        return self._send(request, r.GetOrganizationMailMessagesResponse, query=query)

    @apiendpoint(url="/api/v1/organizations/{id}/merge", method="PUT")
    def merge_organizations(
        self, request: httpx.Request, /, id: int, data: s.MergeOrganizationsRequest
    ) -> r.MergeOrganizationsResponse:
        return self._send(request, r.MergeOrganizationsResponse, body=data)

    @apiendpoint(url="/api/v1/organizations/{id}/permittedUsers", method="GET")
    def get_organization_users(
        self, request: httpx.Request, /, id: int
    ) -> r.GetOrganizationUsersResponse:
        return self._send(request, r.GetOrganizationUsersResponse)

    @apiendpoint(url="/api/v2/organizations", method="GET")
    def get_organizations(
        self, request: httpx.Request, /, *, query: s.GetOrganizationsQuery | None = None
    ) -> r.GetOrganizationsResponse:
        return self._send(request, r.GetOrganizationsResponse, query=query)

    @apiendpoint(url="/api/v2/organizations", method="POST")
    def add_organization(
        self, request: httpx.Request, /, data: s.AddOrganizationRequest
    ) -> r.AddOrganizationResponse:
        return self._send(request, r.AddOrganizationResponse, body=data)

    @apiendpoint(url="/api/v2/organizations/{id}", method="DELETE")
    def delete_organization(
        self, request: httpx.Request, /, id: int
    ) -> r.DeleteOrganizationResponse:
        return self._send(request, r.DeleteOrganizationResponse)

    @apiendpoint(url="/api/v2/organizations/{id}", method="GET")
    def get_organization(
        self, request: httpx.Request, /, id: int, *, query: s.GetOrganizationQuery | None = None
    ) -> r.GetOrganizationResponse:
        return self._send(request, r.GetOrganizationResponse, query=query)

    @apiendpoint(url="/api/v2/organizations/{id}", method="PATCH")
    def update_organization(
        self, request: httpx.Request, /, id: int, data: s.UpdateOrganizationRequest | None = None
    ) -> r.UpdateOrganizationResponse:
        return self._send(request, r.UpdateOrganizationResponse, body=data)

    @apiendpoint(url="/api/v2/organizations/{id}/followers", method="GET")
    def get_organization_followers(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationFollowersQuery | None = None,
    ) -> r.GetOrganizationFollowersResponse:
        return self._send(request, r.GetOrganizationFollowersResponse, query=query)

    @apiendpoint(url="/api/v2/organizations/{id}/followers", method="POST")
    def add_organization_follower(
        self, request: httpx.Request, /, id: int, data: s.AddOrganizationFollowerRequest
    ) -> r.AddOrganizationFollowerResponse:
        return self._send(request, r.AddOrganizationFollowerResponse, body=data)

    @apiendpoint(url="/api/v2/organizations/{id}/followers/changelog", method="GET")
    def get_organization_followers_changelog(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationFollowersChangelogQuery | None = None,
    ) -> r.GetOrganizationFollowersChangelogResponse:
        return self._send(request, r.GetOrganizationFollowersChangelogResponse, query=query)

    @apiendpoint(url="/api/v2/organizations/{id}/followers/{follower_id}", method="DELETE")
    def delete_organization_follower(
        self, request: httpx.Request, /, id: int, follower_id: int
    ) -> r.DeleteOrganizationFollowerResponse:
        return self._send(request, r.DeleteOrganizationFollowerResponse)

    @apiendpoint(url="/api/v2/organizations/search", method="GET")
    def search_organization(
        self, request: httpx.Request, /, query: s.SearchOrganizationQuery
    ) -> r.SearchOrganizationResponse:
        return self._send(request, r.SearchOrganizationResponse, query=query)
