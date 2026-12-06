import cattr

from typing import Protocol


class Logger(Protocol):
    def info(self, msg: str, *args: object) -> None: ...
    def error(self, msg: str, *args: object) -> None: ...
    def warning(self, msg: str, *args: object) -> None: ...


class ModelBase:
    def serialize(self) -> dict:
        return cattr.unstructure(self)

    def serialize_wo_none(self) -> dict:
        data = cattr.unstructure(self)
        return {k: v for k, v in data.items() if v is not None}
