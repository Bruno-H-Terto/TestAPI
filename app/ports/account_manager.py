from typing import Protocol

from domain import Account


class AccountManager(Protocol):
    account: Account

    def __init__(self, account: Account):
        self.account = account
