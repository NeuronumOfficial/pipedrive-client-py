# pipedrive-client

A Python client library for the Pipedrive REST API. It provides typed request and response models, resource-specific endpoint methods, API-token authentication, pagination models, file uploads and downloads, and context-managed HTTP connections.

## Technology Stack

- Python 3.11+
- [HTTPX](https://www.python-httpx.org/) 0.29.x for HTTP requests
- [attrs](https://www.attrs.org/) 26.1.x for typed models
- [cattrs](https://cattrs.readthedocs.io/) 26.2.x for model conversion
- [Pixi](https://pixi.sh/) for environments and project tasks
- [Hatchling](https://hatch.pypa.io/latest/build/) for packaging
- [Ruff](https://docs.astral.sh/ruff/) 0.17.6 and [Black](https://black.readthedocs.io/) 26.12.0 for linting and formatting
- Python `unittest` for tests

## Project Architecture

```text
PipedriveClient
  |-- context-managed HTTPX client
  |-- API-token authentication
  |-- PipedriveResourceClient
  |     |-- request construction and serialization
  |     |-- redirects, response handling, and logging
  `-- resource descriptors
        |-- activity, deal, person, organization, ...
        `-- client.py / schemas.py / responses.py
```

`PipedriveClient` owns the shared HTTPX client and exposes resource clients through descriptors. Resource packages contain endpoint methods, attrs/cattrs request and query models, and typed response models. The endpoint decorator builds the Pipedrive URL and hides the internal HTTPX `Request` argument from the public method signature.

Request models omit unset fields, while response fields remain optional where Pipedrive may omit values. JSON and multipart payloads are serialized according to the endpoint, and successful API responses are converted to typed Python objects.

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Pixi
- A Pipedrive API token and API base URL

### Installation

Clone the repository and install the editable development environment:

```sh
git clone <repository-url>
cd pipedrive-client
pixi install
```

You can also install the package from PyPI:

```sh
python -m pip install pipedrive-client-py
```

### Releasing

Pushing a `v*` tag runs [publish.yml](.github/workflows/publish.yml), which builds the package and uploads it to PyPI. The tag must match `version` in `pyproject.toml`. Requires the `PYPI_API_TOKEN` repository secret.

```sh
# bump version in pyproject.toml, commit, then:
git tag v0.1.0
git push origin v0.1.0
```

### Usage

Set the Pipedrive API base URL and token in the environment:

```sh
export PIPEDRIVE_API_BASE_URL="https://api.pipedrive.com"
export PIPEDRIVE_API_TOKEN="your-api-token"
```

Then use the client inside a context manager:

```python
import os

from pipedrive_client import NewDeal, PipedriveClient

with PipedriveClient(
    base_url=os.environ["PIPEDRIVE_API_BASE_URL"],
    api_key=os.environ["PIPEDRIVE_API_TOKEN"],
) as client:
    deals = client.deal.get_all_deals()
    deal = client.deal.get_deal(id=42)
    created = client.deal.create_deal(NewDeal(title="Example deal"))
```

The HTTP client is created when entering the context and closed on exit. Resource operations require an active context manager.

A concrete deal usage example:

```python
from pipedrive_client import NewDiscount, UpdateDeal
from pipedrive_client.deal.schemas import CursorQuery, DealListQuery, DealSearchQuery

page = client.deal.get_all_deals_page(query=DealListQuery(status=["open"], limit=100))

updated = client.deal.update_deal(
    42,
    UpdateDeal(value=0, custom_fields={"custom_field_key": None}),
)

discount = client.deal.add_deal_discount(
    42,
    NewDiscount(description="Promotion", amount=10, type="percentage"),
)

followers = client.deal.get_deal_followers(42, query=CursorQuery(limit=100))
found = client.deal.search_deals(
    "Example",
    query=DealSearchQuery(fields=["title"]),
)
```

List calls retrieve one page. Use the page-oriented method and cursor metadata when pagination across results is required.

## Key Features

- Context-managed HTTPX connections
- Pipedrive API-token authentication
- Typed endpoint methods for Pipedrive resources
- Typed attrs/cattrs request, query, and response models
- Automatic omission of unset request fields
- JSON, form, multipart, and binary request support
- Binary file downloads with redirect-token protection
- Cursor and offset pagination models
- Pipedrive API and HTTP error propagation
- Support for Pipedrive v1 and v2 operations, with v2 preferred when both expose the same operation

## Project Structure

```text
src/pipedrive_client/
├── __init__.py                 # Public exports
├── base_client.py              # Shared HTTP and resource behavior
├── base_schema.py              # Conversion and serialization primitives
├── decorators.py               # Endpoint decorator and public signatures
├── rest_api.py                 # Main PipedriveClient and resource descriptors
└── <resource>/                 # One package per Pipedrive resource
    ├── client.py               # Endpoint methods
    ├── schemas.py              # Request and query models
    ├── responses.py            # Typed response models
    └── __init__.py
```

The repository contains 47 resource packages, including deals, people, organizations, activities, pipelines, projects, files, and webhooks.

## Development Workflow

Use Pixi tasks for local development:

```sh
pixi install
pixi run test
pixi run ruff check .
pixi run black -l 110 --check .
```

The lint workflow runs for pushes to `master` and for pull requests. It checks with Python 3.11, Ruff 0.17.6, and Black 26.12.0. Run formatting and lint checks locally before opening a pull request.

A documented branching or release strategy is not currently present in the repository.

## Coding Standards

- Use Python 3.11 syntax and typing where appropriate.
- Keep public endpoint signatures free of internal HTTPX `Request` parameters.
- Keep resource code consistent with the `client.py`, `schemas.py`, and `responses.py` package pattern.
- Use attrs classes for request, response, and query models.
- Omit unset values from request payloads; preserve explicit `False`, `0`, and user-specified `None` inside custom field dictionaries where clearing is required.
- Use snake_case for Python methods and attributes.
- Return typed response models for API operations.
- Use descriptive logger messages for local validation and API failures.
- Format Python with Black at a line length of 110 characters.
- Treat Ruff findings as part of the pull-request quality gate.

## Testing

The project defines this Pixi test task:

```sh
pixi run test
```

It expands to:

```sh
python -m unittest discover -s tests
```

No `tests/` directory is present in the current checkout, so this task currently has no tests to execute. When adding tests, place them under `tests/` and use `unittest` discovery-compatible modules and methods.

GitHub Actions currently provides lint validation; there is no dedicated test workflow in `.github/workflows` yet.

## Contributing

1. Create a focused branch for your change.
2. Keep changes scoped to the affected Pipedrive resource or shared client infrastructure.
3. Follow the existing resource package layout and endpoint decorator pattern.
4. Add or update typed schemas and response models with the endpoint implementation.
5. Add focused `unittest` coverage under `tests/` for behavior changes.
6. Run the test task and both lint/format checks before submitting.

```sh
pixi run test
pixi run ruff check .
pixi run black -l 110 --check .
```

Before changing shared serialization or HTTP behavior, inspect [base_client.py](src/pipedrive_client/base_client.py), [base_schema.py](src/pipedrive_client/base_schema.py), and [decorators.py](src/pipedrive_client/decorators.py) because those modules affect every resource.

## License

MIT License. See [LICENSE](LICENSE).
