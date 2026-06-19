import psycopg

from domain import Account, Organization, User


class PostgresAccountManager:
    def __init__(self, connection: psycopg.Connection):
        self._connection = connection

    def create_account(self, account: Account) -> Account:
        self._insert_account(account)

        return account

    def create_user(self, user: User) -> User:
        if user.account is not None:
            self._insert_account(user.account)

        with self._connection.cursor() as cursor:
            cursor.execute(
                """
                insert into users (
                    uuid,
                    account_uuid,
                    created_at,
                    updated_at,
                    deleted_at
                ) values (%s, %s, %s, %s, %s)
                """,
                (
                    str(user.uuid),
                    str(user.account.uuid) if user.account is not None else None,
                    user.created_at,
                    user.updated_at,
                    user.deleted_at,
                ),
            )
        self._connection.commit()

        return user

    def create_organization(self, organization: Organization) -> Organization:
        if organization.account is not None:
            self._insert_account(organization.account)

        with self._connection.cursor() as cursor:
            cursor.execute(
                """
                insert into organizations (
                    uuid,
                    organization_code,
                    account_uuid,
                    created_at,
                    updated_at,
                    deleted_at
                ) values (%s, %s, %s, %s, %s, %s)
                """,
                (
                    str(organization.uuid),
                    organization.organization_code,
                    (
                        str(organization.account.uuid)
                        if organization.account is not None
                        else None
                    ),
                    organization.created_at,
                    organization.updated_at,
                    organization.deleted_at,
                ),
            )
        self._connection.commit()

        return organization

    def _insert_account(self, account: Account) -> None:
        with self._connection.cursor() as cursor:
            cursor.execute(
                """
                insert into accounts (
                    uuid,
                    name,
                    email,
                    password,
                    bio,
                    created_at,
                    updated_at,
                    deleted_at
                ) values (%s, %s, %s, %s, %s, %s, %s, %s)
                on conflict (uuid) do nothing
                """,
                (
                    str(account.uuid),
                    account.name,
                    account.email,
                    account.password,
                    account.bio,
                    account.created_at,
                    account.updated_at,
                    account.deleted_at,
                ),
            )
        self._connection.commit()
