# pipedrive-client

A Python client for the Pipedrive API.

## Setup

Install [Pixi](https://pixi.sh), then run:

```sh
pixi install
pixi run test
```

## Usage

Set `PIPEDRIVE_API_BASE_URL` and `PIPEDRIVE_API_TOKEN` in your environment:

Endpoint paths are appended to the base URL, preserving any base path prefix.
Requests inherit the client's API-token header.
The `apiendpoint` decorator declares each URL and HTTP method and injects the
request internally. Public signatures expose only endpoint inputs, such as
`get_deal(id)`, not the injected request.

```python
import os

from pipedrive_client import NewDeal, PipedriveClient

with PipedriveClient(
    base_url=os.environ["PIPEDRIVE_API_BASE_URL"],
    api_key=os.environ["PIPEDRIVE_API_TOKEN"],
) as client:
    deals = client.deal.get_all_deals()
    deal = client.deal.get_deal(id=42)
    new_deal = client.deal.create_deal(NewDeal(title="Example"))
```

The HTTP client is created when the `with` block starts and closed when it
exits, even if an exception occurs. All resource operations require an active
`with` block.

## All resources

Every resource in the [API reference](https://developers.pipedrive.com/docs/api/v1)
is available as a `PipedriveClient` attribute named after the singular resource:
`client.activity`, `client.activity_field`, `client.activity_type`, `client.billing`,
`client.call_log`, `client.channel`, `client.currency`, `client.deal`,
`client.deal_field`, `client.deal_installment`, `client.deal_product`, `client.file`,
`client.filter`, `client.goal`, `client.item_search`, `client.lead`,
`client.lead_field`, `client.lead_label`, `client.lead_source`, `client.legacy_team`,
`client.mailbox`, `client.meeting`, `client.note`, `client.note_field`,
`client.organization`, `client.organization_field`,
`client.organization_relationship`, `client.permission_set`, `client.person`,
`client.person_field`, `client.pipeline`, `client.product`, `client.product_field`,
`client.project`, `client.project_board`, `client.project_field`,
`client.project_phase`, `client.project_template`, `client.recent`, `client.role`,
`client.stage`, `client.task`, `client.user`, `client.user_connection`,
`client.user_setting` and `client.webhook`.

Apart from deals, these resources were generated from Pipedrive's
[v1](https://developers.pipedrive.com/docs/api/v1/openapi.yaml) and
[v2](https://developers.pipedrive.com/docs/api/v1/openapi-v2.yaml) OpenAPI specs.
When an operation exists in both versions, only the v2 operation is exposed,
which matches the reference. Method names are the snake_case `operationId`, for
example `getPersons` becomes `client.person.get_persons`. Each resource package
contains:

- `client.py` – one method per operation, with path parameters as arguments;
- `schemas.py` – typed `<Operation>Query` and `<Operation>Request` models;
- `responses.py` – a typed `<Operation>Response` model for every operation.

```python
from pipedrive_client.file.schemas import AddFileRequest
from pipedrive_client.person.schemas import AddPersonRequest, GetPersonsQuery

# Inside the PipedriveClient with block:
people = client.person.get_persons(query=GetPersonsQuery(limit=100))
created = client.person.add_person(AddPersonRequest(name="Jane Doe"))
upload = client.file.add_file(AddFileRequest(file=("notes.txt", b"hello"), deal_id=42))
content = client.file.download_file(7)  # bytes
```

File downloads follow redirects, retaining the API-token header only for
same-origin redirects. Once removed, the token is not restored on later hops.
Redirect chains are bounded by the HTTP client's redirect limit.

Operations with required query parameters take the query model as a positional
argument; otherwise `query=` is keyword-only. The request body is the `data`
argument, which can be passed positionally. Request models
omit unset fields at every nesting level. Uploads accept `bytes`, a binary
file object, or a `(filename, content[, content_type])` tuple. JSON keys that
are not valid Python names use a trailing underscore or a safe identifier
(`from_`, `period_start` for `period.start`) and keep the Pipedrive key on
the wire. Response fields are optional because Pipedrive omits fields
depending on the request and account. V1 custom fields returned as top-level
hash keys are not part of the generated models.
OAuth 2.0 endpoints are not included: they use `oauth.pipedrive.com` and client
credentials instead of the API token.

## Deal endpoints

All 32 operations in the [Deals reference](https://developers.pipedrive.com/docs/api/v1/Deals)
are available through `client.deal`, using the API version specified by the
reference. Existing `get_all_deals`, `get_deal`, and `create_deal` calls still
return `tuple[Deal, ...]`, `Deal`, and `Deal`, respectively.

Other operations return `ApiResponse[T]` with typed `data`, `additional_data`
and `related_objects`. Response models live in
[deal/responses.py](src/pipedrive_client/deal/responses.py); request models live
in [deal/schemas.py](src/pipedrive_client/deal/schemas.py).
Custom fields and heterogeneous flow-event payloads remain dictionaries because
their keys and values depend on the account or event.

```python
from pipedrive_client import NewDiscount, UpdateDeal
from pipedrive_client.deal.schemas import CursorQuery, DealListQuery, DealSearchQuery

# Inside the PipedriveClient with block:
page = client.deal.get_all_deals_page(
    query=DealListQuery(status=["open"], limit=100)
)
if page.additional_data and page.additional_data.next_cursor:
    next_page = client.deal.get_all_deals_page(
        query=DealListQuery(
            status=["open"], limit=100, cursor=page.additional_data.next_cursor
        )
    )

updated = client.deal.update_deal(
    42, UpdateDeal(value=0, custom_fields={"custom_field_key": None})
)
discount = client.deal.add_deal_discount(
    42, NewDiscount(description="Promotion", amount=10, type="percentage")
)
followers = client.deal.get_deal_followers(42, query=CursorQuery(limit=100))
found = client.deal.search_deals("Example", query=DealSearchQuery(fields=["title"]))
```

Query models omit unset values, encode list parameters as comma-separated
strings, and preserve `False` and `0`. Patch models omit unset fields;
`custom_fields={"key": None}` explicitly clears that custom field.
HTTP errors, API-reported failures, and malformed responses raise exceptions.
Other parameter constraints are validated by Pipedrive.

List calls retrieve **one page**, not every page. Use `get_all_deals_page` instead
of `get_all_deals` when you need the next cursor. V2 cursor pagination is exposed
as `response.additional_data.next_cursor`; V1 offset pagination is exposed as
`response.additional_data.pagination` (or directly on `additional_data` when the
API supplies it that way). Some V1 collections return `data=None` when empty.

| Operation | Method |
| --- | --- |
| List deals / list with pagination metadata | `get_all_deals` / `get_all_deals_page` |
| Deal details / create / update / delete | `get_deal` / `create_deal` / `update_deal` / `delete_deal` |
| Field changelog / updates / files / mail | `get_deal_changelog` / `get_deal_updates` / `get_deal_files` / `get_deal_mail_messages` |
| Conversion / conversion status | `convert_deal_to_lead` / `get_deal_conversion_status` |
| Discounts: list / add / update / delete | `get_deal_discounts` / `add_deal_discount` / `update_deal_discount` / `delete_deal_discount` |
| Followers: list / changelog / add / delete | `get_deal_followers` / `get_deal_followers_changelog` / `add_deal_follower` / `delete_deal_follower` |
| Participants: list / changelog / add / delete | `get_deal_participants` / `get_deal_participants_changelog` / `add_deal_participant` / `delete_deal_participant` |
| Permitted users | `get_deal_users` |
| Archived deals / search | `get_archived_deals` / `search_deals` |
| Summary / archived summary | `get_deals_summary` / `get_archived_deals_summary` |
| Timeline / archived timeline | `get_deals_timeline` / `get_archived_deals_timeline` |
| Duplicate / merge | `duplicate_deal` / `merge_deals` |

`get_deals_timeline` and `get_archived_deals_timeline` require a
`DealTimelineQuery` containing `start_date`, `interval`, `amount`, and `field_key`.
Archived summary and archived timeline endpoints are deprecated by Pipedrive.
Deal deletion is permanent after 30 days; successful conversion to a lead marks
the original deal deleted, and merging changes the source deal.
