import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    app_env: str = "development"
    version: str = "0.1.0"
    redis_url: str = "redis://localhost:6379/0"
    sqlite_path: str = ":memory:"
    database_url: str = "sqlite:///./my_store.db"
    postgres_url: str | None = None
    mongo_url: str = "mongodb://localhost:27017"
    mongo_database: str = "my_store"
    mongo_tasks_collection: str = "tasks"
    kafka_bootstrap_servers: str | None = None

    def load_env(self):
        return Settings(
            app_env=os.getenv("APP_ENV", self.app_env),
            version=os.getenv("VERSION", self.version),
            redis_url=os.getenv("REDIS_URL", self.redis_url),
            sqlite_path=os.getenv("SQLITE_PATH", self.sqlite_path),
            database_url=os.getenv("DATABASE_URL", self.database_url),
            postgres_url=os.getenv("POSTGRES_URL", self.postgres_url or ""),
            mongo_url=os.getenv("MONGO_URL", self.mongo_url),
            mongo_database=os.getenv("MONGO_DATABASE", self.mongo_database),
            mongo_tasks_collection=os.getenv(
                "MONGO_TASKS_COLLECTION",
                self.mongo_tasks_collection,
            ),
            kafka_bootstrap_servers=os.getenv(
                "KAFKA_BOOTSTRAP_SERVERS",
                self.kafka_bootstrap_servers or "",
            ),
        )
