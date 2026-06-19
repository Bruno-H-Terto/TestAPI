from dataclasses import dataclass, field
from uuid import UUID, uuid4

from domain.entities.common import Model


@dataclass(frozen=True, slots=True, kw_only=True)
class Role(Model):
    uuid: UUID
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Session(Model):
    expires_at_timestamp: int
    token: UUID = field(default_factory=uuid4)
    number_calls: int = field(default=0)


@dataclass(frozen=True, slots=True, kw_only=True)
class Account(Model):
    uuid: UUID
    bio: str
    name: str
    email: str
    password: str = field(repr=False)
    roles: list[Role] = field(default_factory=list)
    session: Session | None = field(default=None)

    @property
    def has_session(self) -> bool:
        return self.session is not None


@dataclass(frozen=True, slots=True, kw_only=True)
class User(Model):
    uuid: UUID
    account: Account | None = field(default=None)


@dataclass(frozen=True, slots=True, kw_only=True)
class Organization(Model):
    uuid: UUID
    organization_code: str
    account: Account | None = field(default=None)
