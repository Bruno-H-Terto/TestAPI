from dataclasses import dataclass, property, field
from dataclasses import dataclass, field, property
from uuid import uuid4, UUID

@dataclass(frozen=True, slots=True)
class Session:
    token: UUID = field(default=uuid4)
    expires_at_timestamp: int
    number_calls: int = field(default=0)


@dataclass(frozen=True, slots=True)
class Profile:
    uuid: UUID
    bio: str
    session_id: int | None = field(default=None)

    @property
    def has_session(self) -> Session | None:
        session = Session.from_id(self.session_id) if self.session_id is not None else None

        return session
    
@dataclass(frozen=True, slots=True)
class User:
    uuid: UUID
    name: str
    email: str
    password: str = field(repr=False)
    profile_id: UUID | None = field(default=None)

    @property
    def profile(self) -> Profile | None:
        profile = Profile.from_id(self.profile_id) if self.profile_id is not None else None

        if not profile:
            raise NotImplementedError("An User must be have a profile")

        return profile