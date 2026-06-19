import sqlite3

from domain import Account, Organization, User


class Sqlite3AccountManager:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def create_account(self, account: Account) -> Account:
        self._insert_account(account)

        return account

    def create_user(self, user: User) -> User:
        if user.account is not None:
            self._insert_account(user.account)

        self._connection.execute(
            """
            insert into users (
                uuid,
                account_uuid,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?)
            """,
            (
                str(user.uuid),
                str(user.account.uuid) if user.account is not None else None,
                user.created_at.isoformat(),
                user.updated_at.isoformat(),
                user.deleted_at.isoformat() if user.deleted_at is not None else None,
            ),
        )
        self._connection.commit()

        return user

    def create_organization(self, organization: Organization) -> Organization:
        if organization.account is not None:
            self._insert_account(organization.account)

        self._connection.execute(
            """
            insert into organizations (
                uuid,
                organization_code,
                account_uuid,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?)
            """,
            (
                str(organization.uuid),
                organization.organization_code,
                (
                    str(organization.account.uuid)
                    if organization.account is not None
                    else None
                ),
                organization.created_at.isoformat(),
                organization.updated_at.isoformat(),
                (
                    organization.deleted_at.isoformat()
                    if organization.deleted_at is not None
                    else None
                ),
            ),
        )
        self._connection.commit()

        return organization

    def _insert_account(self, account: Account) -> None:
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
        self._connection.commit()
