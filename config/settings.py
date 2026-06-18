import os
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Settings:
    version: str

    def load_env(self):
        self.version = os.getenv("VERSION", "0.1.0")

        return self