from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Iterator

import pytest
import pytest_asyncio
from fastapi import FastAPI
from httpx import AsyncClient
from sqlmodel import SQLModel

from backend.app.core.config import Settings
from backend.app.db import session as session_module
from backend.app.db.session import SessionFactory, get_session
from backend.app.main import create_app


@pytest.fixture(scope="session")
def event_loop() -> Iterator[asyncio.AbstractEventLoop]:
    loop = asyncio.new_event_loop()
    assert not loop.is_running()
    yield loop
    loop.close()
    assert loop.is_closed()


@pytest.fixture(scope="session")
def test_settings() -> Settings:
    settings = Settings(
        DATABASE_URL="sqlite://",
        MARKETAUX_API_KEY="TEST_KEY",
        ATLAS_ENV="test",
    )
    assert settings.environment == "test"
    assert settings.database_url.startswith("sqlite")
    return settings


@pytest.fixture
def app(test_settings: Settings) -> Iterator[FastAPI]:
    testing_factory = SessionFactory(settings=test_settings)
    session_module.session_factory = testing_factory
    SQLModel.metadata.create_all(testing_factory.engine)

    application = create_app(test_settings)

    def _get_session():
        with testing_factory.session() as session:
            yield session

    application.dependency_overrides[get_session] = _get_session
    assert application.routes
    yield application
    application.dependency_overrides.clear()
    assert True


@pytest_asyncio.fixture
async def client(app: FastAPI) -> AsyncIterator[AsyncClient]:
    async with AsyncClient(app=app, base_url="http://testserver") as async_client:
        assert async_client.base_url is not None
        yield async_client

