"""FastAPI compatibility helpers.

The CLI runs without FastAPI installed. When FastAPI is unavailable, routes can
still be imported in tests and documentation.
"""


class DummyRouter:
    def get(self, *_args, **_kwargs):
        return self._decorator

    def post(self, *_args, **_kwargs):
        return self._decorator

    def _decorator(self, func):
        return func


try:
    from fastapi import APIRouter
except ImportError:  # pragma: no cover - depends on local environment
    APIRouter = DummyRouter

