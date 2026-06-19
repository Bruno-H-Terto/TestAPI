from dataclasses import dataclass
from uuid import uuid4

import msgspec

from app.ports.application_model import AccountCreate, SessionCreate, SessionResponse
from app.ports.cache_manager import CacheManager
from app.ports.event_publisher import EventPublisher
from app.ports.session_manager import SessionManager
from domain import Account, Session


@dataclass(frozen=True, slots=True)
class SessionUseCase:
    session_manager: SessionManager
    cache_manager: CacheManager
    event_publisher: EventPublisher

    def create_session(self, data: SessionCreate) -> SessionResponse:
        account = _account_from_create(data.account)
        session = self.session_manager.create(
            account,
            Session(expires_at_timestamp=data.expires_at_timestamp),
        )
        self.cache_manager.set(
            f"sessions:{session.token}",
            msgspec.json.encode({"account_uuid": str(account.uuid)}),
            expires_in_seconds=data.expires_at_timestamp,
        )
        self.event_publisher.publish(
            "sessions.created",
            msgspec.json.encode({"token": str(session.token)}),
        )

        return SessionResponse(
            token=session.token,
            expires_at_timestamp=session.expires_at_timestamp,
            number_calls=session.number_calls,
        )


def _account_from_create(data: AccountCreate) -> Account:
    return Account(
        uuid=uuid4(),
        name=data.name,
        email=data.email,
        password=data.password,
        bio=data.bio,
    )
