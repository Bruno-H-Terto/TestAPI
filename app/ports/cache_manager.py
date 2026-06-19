from typing import Protocol


class CacheManager(Protocol):
    def get(self, key: str) -> bytes | None: ...

    def set(
        self,
        key: str,
        value: bytes,
        expires_in_seconds: int | None = None,
    ) -> None: ...

    def delete(self, key: str) -> None: ...
