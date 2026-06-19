from dataclasses import dataclass, field
from uuid import uuid4, UUID
from domain.entities.common import CommonFields

@dataclass(frozen=True, slots=True, kw_only=True)
class Role(CommonFields):
    uuid: UUID
    name: str

@dataclass(frozen=True, slots=True, kw_only=True)
class Session(CommonFields):
    expires_at_timestamp: int
    token: UUID = field(default_factory=uuid4)
    number_calls: int = field(default=0)


@dataclass(frozen=True, slots=True, kw_only=True)
class Profile(CommonFields):
    uuid: UUID
    bio: str
    roles: list[Role] = field(default_factory=list)
    session_id: int | None = field(default=None)

    @property
    def has_session(self) -> Session | None:
        if self.session_id is None:
            return None

        raise NotImplementedError("Session lookup must be handled by a repository")
    
@dataclass(frozen=True, slots=True, kw_only=True)
class User(CommonFields):
    uuid: UUID
    name: str
    email: str
    password: str = field(repr=False)
    profile_id: UUID | None = field(default=None)

    @property
    def profile(self) -> Profile | None:
        if self.profile_id is None:
            raise NotImplementedError("An User must be have a profile")

        raise NotImplementedError("Profile lookup must be handled by a repository")
    

@dataclass(frozen=True, slots=True, kw_only=True)
class Organization(CommonFields):
    uuid: UUID
    name: str
    email: str
    password: str = field(repr=False)
    code: str
    profile_id: UUID | None = field(default=None)
    
    @property
    def profile(self) -> Profile | None:
        if self.profile_id is None:
            raise NotImplementedError("An Organization must be have a profile")

        raise NotImplementedError("Profile lookup must be handled by a repository")
