from fastapi import FastAPI
from config.settings import Settings
from contextlib import asynccontextmanager
from dataclasses import dataclass, field
import httpx
from redis import Redis

@dataclass(frozen=True, slots=True)
class Bootstrap:
    _settings: Settings = field(alias="settings")

    @asynccontextmanager
    async def lifespan(self, app: FastAPI):
        app.state.http_client = httpx.AsyncClient()
        app.state.redis = Redis.from_url(self._settings.redis_url)

        yield

        await app.state.http_client.aclose()
        await app.state.redis.aclose()


config = Settings().load_env()
bootstrap = Bootstrap(settings=config)

app = FastAPI(
    description="Test router for generic cases",
    version=config.version,
    lifespan=bootstrap.lifespan,
    contact={
        "name": "Bruno Herculano",
        "email": "herculanoterto@gmail.com",
        "github": "github.com/Bruno-H-Terto",
    }
)