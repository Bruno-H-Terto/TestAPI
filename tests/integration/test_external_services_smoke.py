import pytest

pytestmark = [pytest.mark.integration, pytest.mark.slow]


@pytest.mark.redis
def test_redis_container_accepts_ping(redis_url):
    from redis import Redis

    client = Redis.from_url(redis_url)
    try:
        assert client.ping() is True
    finally:
        client.close()


@pytest.mark.postgres
def test_postgres_container_accepts_query(postgres_url):
    from sqlalchemy import create_engine, text

    engine = create_engine(postgres_url)
    try:
        with engine.connect() as connection:
            assert connection.execute(text("select 1")).scalar_one() == 1
    finally:
        engine.dispose()


@pytest.mark.mongo
def test_mongo_container_accepts_insert(mongo_url):
    from pymongo import MongoClient

    client = MongoClient(mongo_url)
    try:
        collection = client.test_smoke.items
        result = collection.insert_one({"name": "smoke"})
        document = collection.find_one({"_id": result.inserted_id})
        assert document is not None
        assert document["name"] == "smoke"
    finally:
        client.close()


@pytest.mark.kafka
def test_kafka_container_exposes_bootstrap_server(kafka_bootstrap_servers):
    assert ":" in kafka_bootstrap_servers
