from collections.abc import Iterator

import pytest
from docker.errors import DockerException
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


@pytest.fixture(scope="session")
def app():
    from main import app

    return app


@pytest.fixture
def client(app) -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def sqlite_url(tmp_path) -> str:
    return f"sqlite:///{tmp_path / 'test.db'}"


@pytest.fixture
def sqlite_engine(sqlite_url: str) -> Iterator[Engine]:
    engine = create_engine(sqlite_url)
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture(scope="session")
def redis_url() -> Iterator[str]:
    from testcontainers.redis import RedisContainer

    try:
        with RedisContainer("redis:8-alpine") as container:
            host = container.get_container_host_ip()
            port = container.get_exposed_port(6379)
            yield f"redis://{host}:{port}/0"
    except DockerException as exc:
        pytest.skip(f"Docker is required for Redis integration tests: {exc}")


@pytest.fixture(scope="session")
def postgres_url() -> Iterator[str]:
    from testcontainers.postgres import PostgresContainer

    try:
        with PostgresContainer("postgres:18-alpine") as container:
            yield container.get_connection_url()
    except DockerException as exc:
        pytest.skip(f"Docker is required for Postgres integration tests: {exc}")


@pytest.fixture(scope="session")
def mongo_url() -> Iterator[str]:
    from testcontainers.mongodb import MongoDbContainer

    try:
        with MongoDbContainer("mongo:8") as container:
            yield container.get_connection_url()
    except DockerException as exc:
        pytest.skip(f"Docker is required for Mongo integration tests: {exc}")


@pytest.fixture(scope="session")
def kafka_bootstrap_servers() -> Iterator[str]:
    from testcontainers.kafka import KafkaContainer

    try:
        with KafkaContainer("confluentinc/cp-kafka:8.1.1") as container:
            yield container.get_bootstrap_server()
    except DockerException as exc:
        pytest.skip(f"Docker is required for Kafka integration tests: {exc}")
