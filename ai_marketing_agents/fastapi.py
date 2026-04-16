from __future__ import annotations

import inspect
from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class _Route:
    method: str
    path: str
    endpoint: Callable


class APIRouter:
    def __init__(self, prefix: str = "", tags=None):
        self.prefix = prefix
        self.tags = tags or []
        self.routes: list[_Route] = []

    def post(self, path: str):
        return self._register("POST", path)

    def get(self, path: str):
        return self._register("GET", path)

    def _register(self, method: str, path: str):
        def decorator(func: Callable):
            self.routes.append(_Route(method=method, path=f"{self.prefix}{path}", endpoint=func))
            return func

        return decorator


class FastAPI:
    def __init__(self, title: str = ""):
        self.title = title
        self.routes: list[_Route] = []

    def include_router(self, router: APIRouter):
        self.routes.extend(router.routes)

    def get(self, path: str):
        def decorator(func: Callable):
            self.routes.append(_Route(method="GET", path=path, endpoint=func))
            return func

        return decorator


class Response:
    def __init__(self, status_code: int, data: Any):
        self.status_code = status_code
        self._data = data

    def json(self):
        if hasattr(self._data, "model_dump"):
            return self._data.model_dump()
        return self._to_primitive(self._data)

    def _to_primitive(self, value: Any):
        if hasattr(value, "model_dump"):
            return value.model_dump()
        if isinstance(value, dict):
            return {k: self._to_primitive(v) for k, v in value.items()}
        if isinstance(value, list):
            return [self._to_primitive(v) for v in value]
        return value


class TestClient:
    __test__ = False
    def __init__(self, app: FastAPI):
        self.app = app

    def post(self, path: str, json: dict | None = None):
        return self._request("POST", path, json or {})

    def get(self, path: str):
        return self._request("GET", path, None)

    def _request(self, method: str, path: str, payload: dict | None):
        route = next((r for r in self.app.routes if r.method == method and r.path == path), None)
        if route is None:
            return Response(404, {"detail": "Not Found"})

        try:
            kwargs = self._build_kwargs(route.endpoint, payload)
            result = route.endpoint(**kwargs)
            return Response(200, result)
        except Exception as exc:  # noqa: BLE001
            return Response(500, {"detail": str(exc)})

    @staticmethod
    def _build_kwargs(func: Callable, payload: dict | None) -> dict:
        sig = inspect.signature(func)
        params = list(sig.parameters.values())
        if not params:
            return {}

        first = params[0]
        ann = first.annotation
        if ann is inspect._empty:
            return {first.name: payload}
        if hasattr(ann, "__mro__") and any(cls.__name__ == "BaseModel" for cls in ann.__mro__):
            return {first.name: ann(**(payload or {}))}
        return {first.name: payload}
