from dataclasses import dataclass, field
from datetime import datetime
from enum import IntEnum, StrEnum
from uuid import UUID, uuid4

from domain.entities.account import User
from domain.entities.common import Model


class StatusEnum(IntEnum):
    enqueued = 0
    starting = 5
    paused = 10
    processing = 15
    finished = 20


class StepStatusEnum(IntEnum):
    success = 25
    failed = 30


class HttpMethod(StrEnum):
    get = "GET"
    post = "POST"
    put = "PUT"
    patch = "PATCH"
    delete = "DELETE"


class HttpProtocol(StrEnum):
    http = "http"
    https = "https"


class ResponseFormat(StrEnum):
    json = "json"
    text = "text"
    xml = "xml"
    empty = "empty"


class AssertionTarget(StrEnum):
    response_format = "response_format"
    response_value = "response_value"
    duration_ms = "duration_ms"
    status_code = "status_code"
    protocol = "protocol"


class AssertionOperator(StrEnum):
    equals = "equals"
    not_equals = "not_equals"
    contains = "contains"
    less_than = "less_than"
    less_than_or_equal = "less_than_or_equal"
    greater_than = "greater_than"
    greater_than_or_equal = "greater_than_or_equal"


class PlanExecutionMode(StrEnum):
    immediate = "immediate"
    scheduled = "scheduled"


@dataclass(frozen=True, slots=True, kw_only=True)
class ApiCall(Model):
    url: str
    method: HttpMethod = HttpMethod.get
    protocol: HttpProtocol = HttpProtocol.https
    params: dict[str, str] = field(default_factory=dict)
    bearer_token: str | None = field(default=None, repr=False)
    body: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True, slots=True, kw_only=True)
class ResponseAssertion(Model):
    target: AssertionTarget
    operator: AssertionOperator
    expected: str | int | float | bool | None
    path: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Step(Model):
    id: int
    name: str
    api_call: ApiCall
    status: StepStatusEnum
    assertions: list[ResponseAssertion] = field(default_factory=list)
    effect: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Task(Model):
    name: str
    status: StatusEnum
    description: str | None = None
    steps: list[Step] = field(default_factory=list)
    assertions: list[ResponseAssertion] = field(default_factory=list)
    uuid: UUID = field(default_factory=uuid4)


@dataclass(frozen=True, slots=True, kw_only=True)
class Plan(Model):
    name: str
    description: str
    author: User
    tasks: list[Task]
    uuid: UUID = field(default_factory=uuid4)
    execution_mode: PlanExecutionMode = PlanExecutionMode.immediate
    scheduled_at: datetime | None = None
    executed_at: datetime | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SchedulePlan(Model):
    plan: Plan
    scheduled_at: datetime | None = None
    active: bool = True
