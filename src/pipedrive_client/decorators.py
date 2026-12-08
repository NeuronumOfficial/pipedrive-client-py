from collections.abc import Callable
from functools import wraps
from inspect import signature
from typing import Concatenate, ParamSpec, Protocol, TypeVar

import httpx


class _EndpointClient(Protocol):
    @property
    def _httpx_client(self) -> httpx.Client: ...


_Client = TypeVar("_Client", bound=_EndpointClient)
_Params = ParamSpec("_Params")
_Result = TypeVar("_Result")


def apiendpoint(*, url: str, method: str = "GET"):
    def decorator(
        func: Callable[Concatenate[_Client, httpx.Request, _Params], _Result],
    ) -> Callable[Concatenate[_Client, _Params], _Result]:
        internal_signature = signature(func)
        parameters = list(internal_signature.parameters.values())
        public_signature = internal_signature.replace(
            parameters=[parameters[0], *parameters[2:]]
        )

        @wraps(func)
        def wrapper(
            self: _Client, /, *args: _Params.args, **kwargs: _Params.kwargs
        ) -> _Result:
            bound = public_signature.bind(self, *args, **kwargs)
            bound.apply_defaults()
            request = self._httpx_client.build_request(
                method, url.format(**bound.arguments)
            )
            return func(self, request, *args, **kwargs)

        wrapper.__signature__ = public_signature
        return wrapper

    return decorator
