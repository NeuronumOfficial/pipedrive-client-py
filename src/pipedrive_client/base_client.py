from typing import Any, TypeVar

import attr
import cattr
import httpx

from pipedrive_client.base_schema import Logger, ModelBase, converter

T = TypeVar("T")


def _is_file(value: Any) -> bool:
    return isinstance(value, (bytes, tuple)) or hasattr(value, "read")


def _wire_items(model: ModelBase) -> dict[str, Any]:
    wire_names = converter.unstructure(model)
    return {
        wire: getattr(model, field.name)
        for field, wire in zip(attr.fields(type(model)), wire_names)
        if getattr(model, field.name) is not None
    }


def _strip_none(value: Any) -> Any:
    """Drop unset model fields recursively; explicit None inside plain dicts is kept."""
    if isinstance(value, ModelBase):
        return {key: _strip_none(item) for key, item in _wire_items(value).items()}
    if isinstance(value, (list, tuple)):
        return [_strip_none(item) for item in value]
    if isinstance(value, dict):
        return {key: _strip_none(item) for key, item in value.items()}
    return value


def _pipedrive_error_message(response: httpx.Response) -> str | None:
    try:
        payload = response.json()
    except ValueError:
        return None
    if not isinstance(payload, dict) or not payload.get("error"):
        return None
    code = payload.get("code")
    suffix = f" [code: {code}]" if code else ""
    return f"Pipedrive request failed ({response.status_code}): {payload['error']}{suffix}"


class PipedriveResourceClient:
    _converter: cattr.Converter = converter

    def __init__(self, httpx_client: httpx.Client, logger: Logger, *args, **kwargs) -> None:
        self._httpx_client: httpx.Client = httpx_client
        self._logger: Logger = logger

    def _request(
        self,
        request: httpx.Request,
        *,
        query: ModelBase | None = None,
        body: Any = None,
        params: dict[str, str] | None = None,
        content_type: str = "application/json",
        binary: bool = False,
    ) -> Any:
        query_params = query.serialize_wo_none() if query is not None else {}
        query_params.update(params or {})
        query_params = {
            key: ",".join(map(str, value)) if isinstance(value, list) else value
            for key, value in query_params.items()
        }
        if query_params or body is not None:
            options: dict[str, Any] = {"params": query_params}
            if body is None:
                pass
            elif content_type == "multipart/form-data":
                payload = _wire_items(body)
                options["files"] = {k: v for k, v in payload.items() if _is_file(v)}
                options["data"] = {k: v for k, v in payload.items() if not _is_file(v)}
            elif content_type == "application/x-www-form-urlencoded":
                options["data"] = _strip_none(body)
            elif body is not None:
                options["json"] = _strip_none(body)
            request = self._httpx_client.build_request(request.method, request.url, **options)
        self._logger.info(f"{request.method} {request.url.path}")
        response = self._httpx_client.send(
            request, follow_redirects=False if binary else self._httpx_client.follow_redirects
        )
        redirects = 0
        while binary and response.next_request is not None:
            next_request = response.next_request
            if redirects >= self._httpx_client.max_redirects:
                raise httpx.TooManyRedirects("Exceeded maximum allowed redirects.", request=next_request)
            previous_url = response.request.url
            next_url = next_request.url
            if (previous_url.scheme, previous_url.host, previous_url.port) != (
                next_url.scheme,
                next_url.host,
                next_url.port,
            ):
                next_request.headers.pop("X-API-TOKEN", None)
            response = self._httpx_client.send(next_request, follow_redirects=False)
            redirects += 1
        if response.is_error and (message := _pipedrive_error_message(response)):
            self._logger.error(message)
            raise httpx.HTTPStatusError(message, request=response.request, response=response)
        response.raise_for_status()
        if binary:
            self._logger.info(f"Completed {request.method} {request.url.path}")
            return response.content
        payload = response.json() if response.content else None
        if isinstance(payload, dict) and payload.get("success") is False:
            message = f"Pipedrive request failed: {payload.get('error', payload)}"
            self._logger.error(message)
            raise ValueError(message)
        self._logger.info(f"Completed {request.method} {request.url.path}")
        return payload

    def _send(
        self,
        request: httpx.Request,
        response_type: type[T],
        *,
        query: ModelBase | None = None,
        body: Any = None,
        params: dict[str, str] | None = None,
        content_type: str = "application/json",
    ) -> T:
        return self._converter.structure(
            self._request(request, query=query, body=body, params=params, content_type=content_type),
            response_type,
        )
