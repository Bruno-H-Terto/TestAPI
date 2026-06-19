from dataclasses import dataclass, field
from datetime import datetime
from enum import IntEnum
from uuid import UUID, uuid4

from domain.entities.account import User
from domain.entities.common import CommonFields


class StatusEnum(IntEnum):
    enqueued = 0
    starting = 5
    paused = 10
    processing = 15
    finished = 20


class StepStatusEnum(IntEnum):
    success = 25
    failed = 30


@dataclass(frozen=True, slots=True, kw_only=True)
class Step(CommonFields):
    id: int
    name: str
    effect: str
    status: StepStatusEnum


@dataclass(frozen=True, slots=True, kw_only=True)
class Task(CommonFields):
    name: str
    status: StatusEnum
    description: str | None = None
    steps: list[Step] = field(default_factory=list)
    uuid: UUID = field(default_factory=uuid4)


@dataclass(frozen=True, slots=True, kw_only=True)
class Plan(CommonFields):
    uuid: UUID
    name: str
    description: str
    author: User
    executed_at: datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class SchedulePlan(CommonFields):
    plan: Plan
    scheduled_at: datetime | None = None
    active: bool = True
