from __future__ import annotations

import os
from datetime import date
from typing import Any, get_args, get_origin


class _FieldInfo:
    def __init__(self, default: Any = None, default_factory=None):
        self.default = default
        self.default_factory = default_factory


def Field(default: Any = None, default_factory=None):
    return _FieldInfo(default=default, default_factory=default_factory)


class BaseModel:
    def __init__(self, **kwargs):
        annotations = getattr(self.__class__, "__annotations__", {})
        for name, typ in annotations.items():
            if name in kwargs:
                value = kwargs[name]
            else:
                value = getattr(self.__class__, name, None)
                if isinstance(value, _FieldInfo):
                    if value.default_factory is not None:
                        value = value.default_factory()
                    else:
                        value = value.default
            parsed = self._coerce_type(value, typ)
            setattr(self, name, parsed)

    @classmethod
    def _coerce_type(cls, value: Any, typ: Any):
        if value is None:
            return None

        origin = get_origin(typ)
        args = get_args(typ)

        if origin in (list, list[Any]):
            if isinstance(value, list):
                return value
            return [value]

        if origin is None and typ is date and isinstance(value, str):
            return date.fromisoformat(value)

        if origin is not None and args:
            # Optional[T] = Union[T, NoneType]
            if any(a is type(None) for a in args):
                valid = [a for a in args if a is not type(None)]
                if valid:
                    return cls._coerce_type(value, valid[0])

        return value

    def model_copy(self, update: dict | None = None):
        data = self.model_dump()
        if update:
            data.update(update)
        return self.__class__(**data)

    def model_dump(self) -> dict:
        return {k: getattr(self, k) for k in getattr(self.__class__, "__annotations__", {})}
