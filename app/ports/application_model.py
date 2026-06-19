from uuid import UUID

import msgspec

from domain import (
    AssertionOperator,
    AssertionTarget,
    HttpMethod,
    HttpProtocol,
    PlanExecutionMode,
    StatusEnum,
)


class ErrorResponse(msgspec.Struct, frozen=True, kw_only=True):
    detail: str


class AccountCreate(msgspec.Struct, frozen=True, kw_only=True):
    name: str
    email: str
    password: str
    bio: str = ""


class AccountResponse(msgspec.Struct, frozen=True, kw_only=True):
    uuid: UUID
    name: str
    email: str
    bio: str
    has_session: bool


class UserCreate(msgspec.Struct, frozen=True, kw_only=True):
    account: AccountCreate


class UserResponse(msgspec.Struct, frozen=True, kw_only=True):
    uuid: UUID
    account: AccountResponse | None


class OrganizationCreate(msgspec.Struct, frozen=True, kw_only=True):
    organization_code: str
    account: AccountCreate


class OrganizationResponse(msgspec.Struct, frozen=True, kw_only=True):
    uuid: UUID
    organization_code: str
    account: AccountResponse | None


class SessionCreate(msgspec.Struct, frozen=True, kw_only=True):
    account: AccountCreate
    expires_at_timestamp: int


class SessionResponse(msgspec.Struct, frozen=True, kw_only=True):
    token: UUID
    expires_at_timestamp: int
    number_calls: int


class ApiCallCreate(msgspec.Struct, frozen=True, kw_only=True):
    url: str
    method: HttpMethod = HttpMethod.get
    protocol: HttpProtocol = HttpProtocol.https
    params: dict[str, str] = msgspec.field(default_factory=dict)
    bearer_token: str | None = None
    body: dict[str, str] = msgspec.field(default_factory=dict)


class AssertionCreate(msgspec.Struct, frozen=True, kw_only=True):
    target: AssertionTarget
    operator: AssertionOperator
    expected: str | int | float | bool | None
    path: str | None = None


class AssertionResponse(msgspec.Struct, frozen=True, kw_only=True):
    target: AssertionTarget
    operator: AssertionOperator
    expected: str | int | float | bool | None
    path: str | None


class StepResponse(msgspec.Struct, frozen=True, kw_only=True):
    id: int
    name: str
    url: str
    status: str
    assertions: list[AssertionResponse]


class StepCreate(msgspec.Struct, frozen=True, kw_only=True):
    name: str
    api_call: ApiCallCreate
    assertions: list[AssertionCreate] = msgspec.field(default_factory=list)
    effect: str | None = None


class TaskCreate(msgspec.Struct, frozen=True, kw_only=True):
    name: str
    description: str | None = None
    steps: list[StepCreate] = msgspec.field(default_factory=list)
    assertions: list[AssertionCreate] = msgspec.field(default_factory=list)


class TaskResponse(msgspec.Struct, frozen=True, kw_only=True):
    uuid: UUID
    name: str
    description: str | None = None
    status: StatusEnum
    steps: list[StepResponse]
    assertions: list[AssertionResponse]


class PlanCreate(msgspec.Struct, frozen=True, kw_only=True):
    name: str
    description: str
    author: UserCreate
    tasks: list[TaskCreate]
    scheduled_at: str | None = None


class PlanResponse(msgspec.Struct, frozen=True, kw_only=True):
    uuid: UUID
    name: str
    description: str
    execution_mode: PlanExecutionMode
    scheduled_at: str | None
    tasks: list[TaskResponse]
