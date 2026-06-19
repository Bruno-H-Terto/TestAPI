from typing import Protocol

from domain import Account


class AccountManager(Protocol):
    account: Account

    def create(self): ...

    def destroy(self): ...

    def update(self): ...
