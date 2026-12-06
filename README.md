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
exits, even if an exception occurs. Deal operations require an active `with`
block.
