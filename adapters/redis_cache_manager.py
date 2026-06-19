from redis import Redis


class RedisCacheManager:
    def __init__(self, client: Redis):
        self._client = client

    def get(self, key: str) -> bytes | None:
        value = self._client.get(key)
        return value if isinstance(value, bytes) else None

    def set(
        self,
        key: str,
        value: bytes,
        expires_in_seconds: int | None = None,
    ) -> None:
        self._client.set(key, value, ex=expires_in_seconds)

    def delete(self, key: str) -> None:
        self._client.delete(key)
