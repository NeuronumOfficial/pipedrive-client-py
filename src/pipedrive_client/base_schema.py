from typing import IO, Any, Protocol

import cattr
from cattrs.strategies import configure_union_passthrough

FileContent = (
    bytes | IO[bytes] | tuple[str, bytes | IO[bytes]] | tuple[str, bytes | IO[bytes], str]
)

converter = cattr.Converter()
configure_union_passthrough(int | float | str | bool | None, converter)


class Logger(Protocol):
    def info(self, msg: str, *args: object) -> None: ...
    def error(self, msg: str, *args: object) -> None: ...
    def warning(self, msg: str, *args: object) -> None: ...


class ModelBase:
    def serialize(self) -> dict:
        return converter.unstructure(self)

    def serialize_wo_none(self) -> dict:
        data = converter.unstructure(self)
        return {k: v for k, v in data.items() if v is not None}


def register_renames(cls: type, **renames: str) -> None:
    """Map Python attribute names to Pipedrive keys that are not valid identifiers."""
    overrides: dict[str, Any] = {
        name: cattr.gen.override(rename=wire) for name, wire in renames.items()
    }
    converter.register_structure_hook(
        cls, cattr.gen.make_dict_structure_fn(cls, converter, **overrides)
    )
    converter.register_unstructure_hook(
        cls, cattr.gen.make_dict_unstructure_fn(cls, converter, **overrides)
    )
