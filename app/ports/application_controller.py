from typing import Protocol
from uuid import UUID


class ApplicationController(Protocol):
    def current_session(self, account_id: UUID): ...

    def _sanatizer_params(self): ...
