import sqlite3

from domain import Account, Session


class Sqlite3SessionManager:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def create(self, account: Account, session: Session) -> Session:
        self._connection.execute(
            """
            insert or ignore into accounts (
                uuid,
                name,
                email,
                password,
                bio,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(account.uuid),
                account.name,
                account.email,
                account.password,
                account.bio,
                account.created_at.isoformat(),
                account.updated_at.isoformat(),
                (
                    account.deleted_at.isoformat()
                    if account.deleted_at is not None
                    else None
                ),
            ),
        )
        self._connection.execute(
            """
            insert into sessions (
                token,
                account_uuid,
                expires_at_timestamp,
                number_calls,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(session.token),
                str(account.uuid),
                session.expires_at_timestamp,
                session.number_calls,
                session.created_at.isoformat(),
                session.updated_at.isoformat(),
                (
                    session.deleted_at.isoformat()
                    if session.deleted_at is not None
                    else None
                ),
            ),
        )
        self._connection.commit()

        return session

    def destroy(self, session: Session) -> None:
        self._connection.execute(
            "delete from sessions where token = ?",
            (str(session.token),),
        )
        self._connection.commit()

    def handler(self) -> bool:
        return True

    def authorized(self, account: Account) -> bool:
        if account.session is None:
            return False

        cursor = self._connection.execute(
            """
            select 1
            from sessions
            where token = ? and account_uuid = ?
            limit 1
            """,
            (str(account.session.token), str(account.uuid)),
        )

        return cursor.fetchone() is not None

    def rate_limit(self, account: Account) -> bool:
        return True
