import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    version: str = "0.1.0"
    redis_url: str = "redis://localhost:6379/0"

    def load_env(self):
        return Settings(
            version=os.getenv("VERSION", self.version),
            redis_url=os.getenv("REDIS_URL", self.redis_url),
        )
