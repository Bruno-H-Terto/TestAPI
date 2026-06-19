from typing import Protocol

from domain import Account


class SessionManager(Protocol):
    account: Account

    def create(self) -> str: ...

    def destroy(self) -> None: ...

    def handler(self) -> bool: ...

    def authorized(self) -> bool: ...

    def rate_limit(self) -> bool: ...
