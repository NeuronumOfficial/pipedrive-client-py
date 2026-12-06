import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.person import responses as r
from pipedrive_client.person import schemas as s


class PipedrivePersonClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/persons/{id}/changelog", method="GET")
    def get_person_changelog(
        self, request: httpx.Request, /, id: int, *, query: s.GetPersonChangelogQuery | None = None
    ) -> r.GetPersonChangelogResponse:
        return self._send(request, r.GetPersonChangelogResponse, query=query)

    @apiendpoint(url="/api/v1/persons/{id}/files", method="GET")
    def get_person_files(
        self, request: httpx.Request, /, id: int, *, query: s.GetPersonFilesQuery | None = None
    ) -> r.GetPersonFilesResponse:
        return self._send(request, r.GetPersonFilesResponse, query=query)

    @apiendpoint(url="/api/v1/persons/{id}/flow", method="GET")
    def get_person_updates(
        self, request: httpx.Request, /, id: int, *, query: s.GetPersonUpdatesQuery | None = None
    ) -> r.GetPersonUpdatesResponse:
        return self._send(request, r.GetPersonUpdatesResponse, query=query)

    @apiendpoint(url="/api/v1/persons/{id}/mailMessages", method="GET")
    def get_person_mail_messages(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetPersonMailMessagesQuery | None = None,
    ) -> r.GetPersonMailMessagesResponse:
        return self._send(request, r.GetPersonMailMessagesResponse, query=query)

    @apiendpoint(url="/api/v1/persons/{id}/merge", method="PUT")
    def merge_persons(
        self, request: httpx.Request, /, id: int, data: s.MergePersonsRequest
    ) -> r.MergePersonsResponse:
        return self._send(request, r.MergePersonsResponse, body=data)

    @apiendpoint(url="/api/v1/persons/{id}/permittedUsers", method="GET")
    def get_person_users(self, request: httpx.Request, /, id: int) -> r.GetPersonUsersResponse:
        return self._send(request, r.GetPersonUsersResponse)

    @apiendpoint(url="/api/v1/persons/{id}/picture", method="DELETE")
    def delete_person_picture(
        self, request: httpx.Request, /, id: int
    ) -> r.DeletePersonPictureResponse:
        return self._send(request, r.DeletePersonPictureResponse)

    @apiendpoint(url="/api/v1/persons/{id}/picture", method="POST")
    def add_person_picture(
        self, request: httpx.Request, /, id: int, data: s.AddPersonPictureRequest
    ) -> r.AddPersonPictureResponse:
        return self._send(
            request,
            r.AddPersonPictureResponse,
            body=data,
            content_type="multipart/form-data",
        )

    @apiendpoint(url="/api/v1/persons/{id}/products", method="GET")
    def get_person_products(
        self, request: httpx.Request, /, id: int, *, query: s.GetPersonProductsQuery | None = None
    ) -> r.GetPersonProductsResponse:
        return self._send(request, r.GetPersonProductsResponse, query=query)

    @apiendpoint(url="/api/v2/persons", method="GET")
    def get_persons(
        self, request: httpx.Request, /, *, query: s.GetPersonsQuery | None = None
    ) -> r.GetPersonsResponse:
        return self._send(request, r.GetPersonsResponse, query=query)

    @apiendpoint(url="/api/v2/persons", method="POST")
    def add_person(
        self, request: httpx.Request, /, data: s.AddPersonRequest | None = None
    ) -> r.AddPersonResponse:
        return self._send(request, r.AddPersonResponse, body=data)

    @apiendpoint(url="/api/v2/persons/{id}", method="DELETE")
    def delete_person(self, request: httpx.Request, /, id: int) -> r.DeletePersonResponse:
        return self._send(request, r.DeletePersonResponse)

    @apiendpoint(url="/api/v2/persons/{id}", method="GET")
    def get_person(
        self, request: httpx.Request, /, id: int, *, query: s.GetPersonQuery | None = None
    ) -> r.GetPersonResponse:
        return self._send(request, r.GetPersonResponse, query=query)

    @apiendpoint(url="/api/v2/persons/{id}", method="PATCH")
    def update_person(
        self, request: httpx.Request, /, id: int, data: s.UpdatePersonRequest | None = None
    ) -> r.UpdatePersonResponse:
        return self._send(request, r.UpdatePersonResponse, body=data)

    @apiendpoint(url="/api/v2/persons/{id}/followers", method="GET")
    def get_person_followers(
        self, request: httpx.Request, /, id: int, *, query: s.GetPersonFollowersQuery | None = None
    ) -> r.GetPersonFollowersResponse:
        return self._send(request, r.GetPersonFollowersResponse, query=query)

    @apiendpoint(url="/api/v2/persons/{id}/followers", method="POST")
    def add_person_follower(
        self, request: httpx.Request, /, id: int, data: s.AddPersonFollowerRequest
    ) -> r.AddPersonFollowerResponse:
        return self._send(request, r.AddPersonFollowerResponse, body=data)

    @apiendpoint(url="/api/v2/persons/{id}/followers/changelog", method="GET")
    def get_person_followers_changelog(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetPersonFollowersChangelogQuery | None = None,
    ) -> r.GetPersonFollowersChangelogResponse:
        return self._send(request, r.GetPersonFollowersChangelogResponse, query=query)

    @apiendpoint(url="/api/v2/persons/{id}/followers/{follower_id}", method="DELETE")
    def delete_person_follower(
        self, request: httpx.Request, /, id: int, follower_id: int
    ) -> r.DeletePersonFollowerResponse:
        return self._send(request, r.DeletePersonFollowerResponse)

    @apiendpoint(url="/api/v2/persons/{id}/picture", method="GET")
    def get_person_picture(self, request: httpx.Request, /, id: int) -> r.GetPersonPictureResponse:
        return self._send(request, r.GetPersonPictureResponse)

    @apiendpoint(url="/api/v2/persons/search", method="GET")
    def search_persons(
        self, request: httpx.Request, /, query: s.SearchPersonsQuery
    ) -> r.SearchPersonsResponse:
        return self._send(request, r.SearchPersonsResponse, query=query)
