import sqlite3
from contextlib import asynccontextmanager
from dataclasses import dataclass

import httpx
import psycopg
from confluent_kafka import Producer
from fastapi import FastAPI
from pymongo import MongoClient
from redis import Redis

from adapters.account_manager import Sqlite3AccountManager
from adapters.kafka_event_publisher import KafkaEventPublisher
from adapters.local_event_publisher import LocalEventPublisher
from adapters.mongo_task_manager import MongoTaskManager
from adapters.postgres_account_manager import PostgresAccountManager
from adapters.redis_cache_manager import RedisCacheManager
from adapters.session_manager import Sqlite3SessionManager
from adapters.sqlite_cache_manager import Sqlite3CacheManager
from adapters.sqlite_schema import initialize_schema
from adapters.task_manager import Sqlite3TaskManager
from app.usecases import AccountUseCase, PlanService, SessionUseCase
from config.settings import Settings
from infra.routers import router


@dataclass(frozen=True, slots=True)
class Bootstrap:
    _settings: Settings

    @asynccontextmanager
    async def lifespan(self, app: FastAPI):
        app.state.http_client = _http_client(self._settings)
        app.state.sqlite = sqlite3.connect(self._settings.sqlite_path)
        initialize_schema(app.state.sqlite)
        app.state.redis = None
        app.state.postgres = None
        app.state.mongo = None

        account_manager = Sqlite3AccountManager(app.state.sqlite)
        task_manager = Sqlite3TaskManager(app.state.sqlite)
        cache_manager = Sqlite3CacheManager(app.state.sqlite)
        event_publisher = LocalEventPublisher()

        if self._settings.app_env != "test":
            app.state.redis = Redis.from_url(self._settings.redis_url)
            cache_manager = RedisCacheManager(app.state.redis)

            if self._settings.postgres_url:
                app.state.postgres = psycopg.connect(self._settings.postgres_url)
                account_manager = PostgresAccountManager(app.state.postgres)

            app.state.mongo = MongoClient(self._settings.mongo_url)
            task_manager = MongoTaskManager(
                app.state.mongo[self._settings.mongo_database][
                    self._settings.mongo_tasks_collection
                ]
            )

            if self._settings.kafka_bootstrap_servers:
                event_publisher = KafkaEventPublisher(
                    Producer(
                        {"bootstrap.servers": (self._settings.kafka_bootstrap_servers)}
                    )
                )

        app.state.account_use_case = AccountUseCase(
            account_manager=account_manager,
            event_publisher=event_publisher,
        )
        app.state.session_use_case = SessionUseCase(
            session_manager=Sqlite3SessionManager(app.state.sqlite),
            cache_manager=cache_manager,
            event_publisher=event_publisher,
        )
        app.state.plan_service = PlanService(
            task_manager=task_manager,
            event_publisher=event_publisher,
            http_client=app.state.http_client,
        )

        yield

        await app.state.http_client.aclose()
        if app.state.postgres is not None:
            app.state.postgres.close()
        if app.state.mongo is not None:
            app.state.mongo.close()
        app.state.sqlite.close()


config = Settings().load_env()
bootstrap = Bootstrap(config)

app = FastAPI(
    description="Test router for generic cases",
    version=config.version,
    lifespan=bootstrap.lifespan,
    contact={
        "name": "Bruno Herculano",
        "email": "herculanoterto@gmail.com",
        "github": "github.com/Bruno-H-Terto",
    },
)
app.include_router(router)


def _http_client(settings: Settings) -> httpx.AsyncClient:
    if settings.app_env == "test":
        return httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda request: httpx.Response(200, json={"ok": True})
            )
        )

    return httpx.AsyncClient()
