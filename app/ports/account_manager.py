from typing import Protocol

from domain import Account, Organization, User


class AccountManager(Protocol):
    def create_account(self, account: Account) -> Account: ...

    def create_user(self, user: User) -> User: ...

    def create_organization(self, organization: Organization) -> Organization: ...
