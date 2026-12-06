import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.deal import responses as r
from pipedrive_client.deal.schemas import (
    ArchivedDealListQuery,
    CursorQuery,
    Deal,
    DealDetailQuery,
    DealFilesQuery,
    DealListQuery,
    DealMailMessagesQuery,
    DealSearchQuery,
    DealSummaryQuery,
    DealTimelineQuery,
    DealUpdatesQuery,
    NewDeal,
    NewDiscount,
    OffsetQuery,
    UpdateDeal,
    UpdateDiscount,
)
from pipedrive_client.decorators import apiendpoint


class PipedriveDealClient(PipedriveResourceClient):
    _converter = r.converter

    @apiendpoint(url="/api/v2/deals", method="GET")
    def get_all_deals(
        self, request: httpx.Request, /, *, query: DealListQuery | None = None
    ) -> tuple[Deal, ...]:
        return r.converter.structure(self._request(request, query=query)["data"], tuple[Deal, ...])

    @apiendpoint(url="/api/v2/deals", method="GET")
    def get_all_deals_page(
        self, request: httpx.Request, /, *, query: DealListQuery | None = None
    ) -> r.DealsResponse:
        return self._send(request, r.DealsResponse, query=query)

    @apiendpoint(url="/api/v2/deals/{id}", method="GET")
    def get_deal(
        self, request: httpx.Request, /, id: int, *, query: DealDetailQuery | None = None
    ) -> Deal:
        return r.converter.structure(self._request(request, query=query)["data"], Deal)

    @apiendpoint(url="/api/v2/deals", method="POST")
    def create_deal(self, request: httpx.Request, /, deal_data: NewDeal) -> Deal:
        return r.converter.structure(self._request(request, body=deal_data)["data"], Deal)

    @apiendpoint(url="/api/v1/deals/{id}/changelog", method="GET")
    def get_deal_changelog(
        self, request: httpx.Request, /, id: int, *, query: CursorQuery | None = None
    ) -> r.ApiResponse[tuple[r.FieldChange, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.FieldChange, ...] | None], query=query)

    @apiendpoint(url="/api/v2/deals/{id}/convert/status/{conversion_id}", method="GET")
    def get_deal_conversion_status(
        self, request: httpx.Request, /, id: int, conversion_id: str
    ) -> r.ApiResponse[r.Conversion]:
        return self._send(request, r.ApiResponse[r.Conversion])

    @apiendpoint(url="/api/v2/deals/{id}/discounts", method="GET")
    def get_deal_discounts(
        self, request: httpx.Request, /, id: int
    ) -> r.ApiResponse[tuple[r.Discount, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.Discount, ...] | None])

    @apiendpoint(url="/api/v1/deals/{id}/files", method="GET")
    def get_deal_files(
        self, request: httpx.Request, /, id: int, *, query: DealFilesQuery | None = None
    ) -> r.ApiResponse[tuple[r.DealFile, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.DealFile, ...] | None], query=query)

    @apiendpoint(url="/api/v1/deals/{id}/flow", method="GET")
    def get_deal_updates(
        self, request: httpx.Request, /, id: int, *, query: DealUpdatesQuery | None = None
    ) -> r.ApiResponse[tuple[r.DealUpdate, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.DealUpdate, ...] | None], query=query)

    @apiendpoint(url="/api/v2/deals/{id}/followers", method="GET")
    def get_deal_followers(
        self, request: httpx.Request, /, id: int, *, query: CursorQuery | None = None
    ) -> r.ApiResponse[tuple[r.Follower, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.Follower, ...] | None], query=query)

    @apiendpoint(url="/api/v2/deals/{id}/followers/changelog", method="GET")
    def get_deal_followers_changelog(
        self, request: httpx.Request, /, id: int, *, query: CursorQuery | None = None
    ) -> r.ApiResponse[tuple[r.FollowerChange, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.FollowerChange, ...] | None], query=query)

    @apiendpoint(url="/api/v1/deals/{id}/mailMessages", method="GET")
    def get_deal_mail_messages(
        self, request: httpx.Request, /, id: int, *, query: DealMailMessagesQuery | None = None
    ) -> r.ApiResponse[tuple[r.MailMessageUpdate, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.MailMessageUpdate, ...] | None], query=query)

    @apiendpoint(url="/api/v1/deals/{id}/participants", method="GET")
    def get_deal_participants(
        self, request: httpx.Request, /, id: int, *, query: OffsetQuery | None = None
    ) -> r.ApiResponse[tuple[r.Participant, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.Participant, ...] | None], query=query)

    @apiendpoint(url="/api/v1/deals/{id}/participantsChangelog", method="GET")
    def get_deal_participants_changelog(
        self, request: httpx.Request, /, id: int, *, query: CursorQuery | None = None
    ) -> r.ApiResponse[tuple[r.ParticipantChange, ...] | None]:
        return self._send(request, r.ApiResponse[tuple[r.ParticipantChange, ...] | None], query=query)

    @apiendpoint(url="/api/v1/deals/{id}/permittedUsers", method="GET")
    def get_deal_users(
        self, request: httpx.Request, /, id: int
    ) -> r.ApiResponse[tuple[int, ...]]:
        return self._send(request, r.ApiResponse[tuple[int, ...]])

    @apiendpoint(url="/api/v2/deals/archived", method="GET")
    def get_archived_deals(
        self, request: httpx.Request, /, *, query: ArchivedDealListQuery | None = None
    ) -> r.DealsResponse:
        return self._send(request, r.DealsResponse, query=query)

    @apiendpoint(url="/api/v2/deals/search", method="GET")
    def search_deals(
        self, request: httpx.Request, /, term: str, *, query: DealSearchQuery | None = None
    ) -> r.ApiResponse[r.SearchResults]:
        if len(term) < (1 if query is not None and query.exact_match else 2):
            message = "Search term must contain at least 2 characters (1 for exact matches)"
            self._logger.error(message)
            raise ValueError(message)
        return self._send(
            request, r.ApiResponse[r.SearchResults], query=query, params={"term": term}
        )

    @apiendpoint(url="/api/v1/deals/summary", method="GET")
    def get_deals_summary(
        self, request: httpx.Request, /, *, query: DealSummaryQuery | None = None
    ) -> r.ApiResponse[r.DealSummary]:
        return self._send(request, r.ApiResponse[r.DealSummary], query=query)

    @apiendpoint(url="/api/v1/deals/summary/archived", method="GET")
    def get_archived_deals_summary(
        self, request: httpx.Request, /, *, query: DealSummaryQuery | None = None
    ) -> r.ApiResponse[r.DealSummary]:
        """Deprecated by Pipedrive."""
        return self._send(request, r.ApiResponse[r.DealSummary], query=query)

    @apiendpoint(url="/api/v1/deals/timeline", method="GET")
    def get_deals_timeline(
        self, request: httpx.Request, /, query: DealTimelineQuery
    ) -> r.ApiResponse[r.TimelinePeriod]:
        return self._send(request, r.ApiResponse[r.TimelinePeriod], query=query)

    @apiendpoint(url="/api/v1/deals/timeline/archived", method="GET")
    def get_archived_deals_timeline(
        self, request: httpx.Request, /, query: DealTimelineQuery
    ) -> r.ApiResponse[r.TimelinePeriod]:
        """Deprecated by Pipedrive."""
        return self._send(request, r.ApiResponse[r.TimelinePeriod], query=query)

    @apiendpoint(url="/api/v2/deals/{id}/convert/lead", method="POST")
    def convert_deal_to_lead(
        self, request: httpx.Request, /, id: int
    ) -> r.ApiResponse[r.Conversion]:
        return self._send(request, r.ApiResponse[r.Conversion])

    @apiendpoint(url="/api/v2/deals/{id}/discounts", method="POST")
    def add_deal_discount(
        self, request: httpx.Request, /, id: int, discount_data: NewDiscount
    ) -> r.ApiResponse[r.Discount]:
        return self._send(request, r.ApiResponse[r.Discount], body=discount_data)

    @apiendpoint(url="/api/v1/deals/{id}/duplicate", method="POST")
    def duplicate_deal(
        self, request: httpx.Request, /, id: int
    ) -> r.ApiResponse[r.LegacyDeal]:
        return self._send(request, r.ApiResponse[r.LegacyDeal])

    @apiendpoint(url="/api/v2/deals/{id}/followers", method="POST")
    def add_deal_follower(
        self, request: httpx.Request, /, id: int, user_id: int
    ) -> r.ApiResponse[r.Follower]:
        return self._send(request, r.ApiResponse[r.Follower], body={"user_id": user_id})

    @apiendpoint(url="/api/v1/deals/{id}/participants", method="POST")
    def add_deal_participant(
        self, request: httpx.Request, /, id: int, person_id: int
    ) -> r.ApiResponse[r.Participant]:
        return self._send(request, r.ApiResponse[r.Participant], body={"person_id": person_id})

    @apiendpoint(url="/api/v1/deals/{id}/merge", method="PUT")
    def merge_deals(
        self, request: httpx.Request, /, id: int, merge_with_id: int
    ) -> r.ApiResponse[r.LegacyDeal]:
        return self._send(request, r.ApiResponse[r.LegacyDeal], body={"merge_with_id": merge_with_id})

    @apiendpoint(url="/api/v2/deals/{id}", method="PATCH")
    def update_deal(
        self, request: httpx.Request, /, id: int, deal_data: UpdateDeal
    ) -> r.ApiResponse[Deal]:
        if deal_data.is_deleted not in (None, False):
            message = "is_deleted may only be false when restoring a deal"
            self._logger.error(message)
            raise ValueError(message)
        return self._send(request, r.ApiResponse[Deal], body=deal_data)

    @apiendpoint(url="/api/v2/deals/{id}/discounts/{discount_id}", method="PATCH")
    def update_deal_discount(
        self, request: httpx.Request, /, id: int, discount_id: str,
        discount_data: UpdateDiscount
    ) -> r.ApiResponse[r.Discount]:
        return self._send(request, r.ApiResponse[r.Discount], body=discount_data)

    @apiendpoint(url="/api/v2/deals/{id}", method="DELETE")
    def delete_deal(
        self, request: httpx.Request, /, id: int
    ) -> r.ApiResponse[r.DeletedItem]:
        return self._send(request, r.ApiResponse[r.DeletedItem])

    @apiendpoint(url="/api/v2/deals/{id}/discounts/{discount_id}", method="DELETE")
    def delete_deal_discount(
        self, request: httpx.Request, /, id: int, discount_id: str
    ) -> r.ApiResponse[r.DeletedItem]:
        return self._send(request, r.ApiResponse[r.DeletedItem])

    @apiendpoint(url="/api/v2/deals/{id}/followers/{follower_id}", method="DELETE")
    def delete_deal_follower(
        self, request: httpx.Request, /, id: int, follower_id: int
    ) -> r.ApiResponse[r.DeletedFollower]:
        return self._send(request, r.ApiResponse[r.DeletedFollower])

    @apiendpoint(url="/api/v1/deals/{id}/participants/{deal_participant_id}", method="DELETE")
    def delete_deal_participant(
        self, request: httpx.Request, /, id: int, deal_participant_id: int
    ) -> r.ApiResponse[r.DeletedItem]:
        return self._send(request, r.ApiResponse[r.DeletedItem])
