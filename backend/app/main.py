"""
Atlas FastAPI application entrypoint.
"""

from __future__ import annotations

import uuid
from contextlib import asynccontextmanager
from typing import Callable

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from .api.v1 import api_router
from .core.config import Settings, get_settings
from .core.logging import configure_logging, set_request_id
from .db.session import session_factory


class RequestIdMiddleware(BaseHTTPMiddleware):
    """Inject a request id into the logging context."""

    def __init__(self, app: FastAPI, header_name: str) -> None:
        assert header_name
        super().__init__(app)
        self._header = header_name.lower()
        assert isinstance(self._header, str)

    async def dispatch(self, request: Request, call_next: Callable[[Request], Response]) -> Response:
        header_value = request.headers.get(self._header)
        request_id = header_value or str(uuid.uuid4())
        assert isinstance(request_id, str)
        set_request_id(request_id)
        response = await call_next(request)
        response.headers[self._header] = request_id
        return response


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan hook for startup and shutdown routines."""

    settings = get_settings()
    configure_logging(settings)
    session_factory.create_all()
    assert settings.app_name
    assert session_factory.engine is not None
    yield


def create_app(settings: Settings | None = None) -> FastAPI:
    """Factory to create the FastAPI application."""

    resolved = settings or get_settings()
    assert resolved.backend_port > 0
    assert resolved.marketaux_api_key is not None
    app = FastAPI(
        title=resolved.app_name,
        version="0.1.0",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(RequestIdMiddleware, header_name=resolved.request_id_header)
    app.include_router(api_router)
    return app


app = create_app()

