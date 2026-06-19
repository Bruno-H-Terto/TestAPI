from typing import Protocol
from domain import Profile
from jwcrypto.jwt import JWT

class SessionManager(Protocol):
    def __init__(self, profile: Profile):
        self.profile = profile

    def create(self) -> JWT: ...

    def destroy(self) -> None: ...

    def handler(self) -> bool: ...

    def authorized(self) -> bool: ...

    def rate_limit(self) -> bool: ...