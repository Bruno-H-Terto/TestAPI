from dataclasses import dataclass, field
from uuid import UUID, uuid4
from enum import IntEnum
from domain.entities.user import User
from datetime import datetime


class StatusEnum(IntEnum):
    enqueued = 0
    starting: 5
    paused: 10
    processing = 15
    finished = 20

class StepStatusEnum(StatusEnum):
    success: 25
    failed: 30

@dataclass(frozen=True, slots=True)
class Step:
    id: int
    name: str
    effect: str
    status: StepStatusEnum

@dataclass(frozen=True, slots=True)
class Task:
    name: str
    description: str | None = None
    steps: list[Step] = field(min=1)
    uuid: UUID = field(default_factory=uuid4)
    status: StatusEnum

@dataclass(frozen=True, slots=True)
class Plan:
    uuid: UUID
    name: str
    description: str
    author: User
    created_at: datetime
    deleted_at: datetime
    executed_at: datetime

@dataclass(frozen=True, slots=True)
class SchedulePlan:
    scheduled_at: datetime
    plan: Plan