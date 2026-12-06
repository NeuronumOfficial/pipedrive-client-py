import logging
from typing import Self

import httpx

from pipedrive_client.base_schema import Logger
from pipedrive_client.deal.client import PipedriveDealClient


class PipedriveClient:
    def __init__(self, base_url: str, api_key: str, logger: Logger | None = None):
        self._base_url = base_url.rstrip("/")
        self._api_key = api_key
        self._logger = logger or logging.getLogger(__name__)
        self._httpx_client: httpx.Client | None = None
        self._deal: PipedriveDealClient | None = None

    @property
    def deal(self) -> PipedriveDealClient:
        if self._deal is None:
            raise RuntimeError("PipedriveClient must be used inside a with block")
        return self._deal

    def __enter__(self) -> Self:
        if self._httpx_client is not None:
            raise RuntimeError("PipedriveClient is already open")
        self._httpx_client = httpx.Client(
            base_url=self._base_url, headers={"X-API-TOKEN": self._api_key}
        )
        self._deal = PipedriveDealClient(self._httpx_client, self._logger)
        return self

    def __exit__(self, *_exc_info: object) -> None:
        if self._httpx_client is not None:
            self._httpx_client.close()
            self._httpx_client = None
            self._deal = None
