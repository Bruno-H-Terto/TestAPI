import sqlite3


class Sqlite3CacheManager:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def get(self, key: str) -> bytes | None:
        row = self._connection.execute(
            "select value from cache_entries where key = ?",
            (key,),
        ).fetchone()
        return row[0] if row is not None else None

    def set(
        self,
        key: str,
        value: bytes,
        expires_in_seconds: int | None = None,
    ) -> None:
        self._connection.execute(
            """
            insert into cache_entries (key, value, expires_in_seconds)
            values (?, ?, ?)
            on conflict (key) do update set
                value = excluded.value,
                expires_in_seconds = excluded.expires_in_seconds
            """,
            (key, value, expires_in_seconds),
        )
        self._connection.commit()

    def delete(self, key: str) -> None:
        self._connection.execute("delete from cache_entries where key = ?", (key,))
        self._connection.commit()
