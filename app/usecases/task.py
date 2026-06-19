import asyncio
from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4

import httpx
import msgspec

from app.ports.application_model import (
    AccountCreate,
    AssertionCreate,
    AssertionResponse,
    PlanCreate,
    PlanResponse,
    StepResponse,
    TaskCreate,
    TaskResponse,
)
from app.ports.event_publisher import EventPublisher
from app.ports.task_manager import TaskManager
from domain import (
    Account,
    ApiCall,
    Plan,
    PlanExecutionMode,
    ResponseAssertion,
    StatusEnum,
    Step,
    StepStatusEnum,
    Task,
    User,
)


@dataclass(frozen=True, slots=True)
class PlanService:
    task_manager: TaskManager
    event_publisher: EventPublisher
    http_client: httpx.AsyncClient

    def create_plan(self, data: PlanCreate) -> Plan:
        plan = self.task_manager.create_plan(_plan_from_create(data))
        self.event_publisher.publish(
            "plans.created",
            msgspec.json.encode({"uuid": str(plan.uuid)}),
        )

        return plan

    def plan_response(self, plan: Plan) -> PlanResponse:
        return _plan_response(plan)

    async def execute_plan(self, plan: Plan) -> None:
        if plan.scheduled_at is not None:
            now = datetime.now(UTC)
            scheduled_at = _aware(plan.scheduled_at)
            if scheduled_at > now:
                await asyncio.sleep((scheduled_at - now).total_seconds())

        for task in plan.tasks:
            for step in task.steps:
                await self._execute_step(step)

        self.event_publisher.publish(
            "plans.executed",
            msgspec.json.encode({"uuid": str(plan.uuid)}),
        )

    async def _execute_step(self, step: Step) -> None:
        headers = {}
        if step.api_call.bearer_token is not None:
            headers["Authorization"] = f"Bearer {step.api_call.bearer_token}"

        await self.http_client.request(
            step.api_call.method.value,
            step.api_call.url,
            params=step.api_call.params,
            json=step.api_call.body or None,
            headers=headers,
        )


def _plan_from_create(data: PlanCreate) -> Plan:
    scheduled_at = (
        datetime.fromisoformat(data.scheduled_at)
        if data.scheduled_at is not None
        else None
    )
    return Plan(
        name=data.name,
        description=data.description,
        author=_user_from_account(data.author.account),
        tasks=[_task_from_create(task) for task in data.tasks],
        execution_mode=(
            PlanExecutionMode.scheduled
            if scheduled_at is not None
            else PlanExecutionMode.immediate
        ),
        scheduled_at=scheduled_at,
    )


def _user_from_account(data: AccountCreate) -> User:
    return User(
        uuid=uuid4(),
        account=Account(
            uuid=uuid4(),
            name=data.name,
            email=data.email,
            password=data.password,
            bio=data.bio,
        ),
    )


def _task_from_create(data: TaskCreate) -> Task:
    return Task(
        name=data.name,
        description=data.description,
        status=StatusEnum.enqueued,
        assertions=[_assertion_from_create(assertion) for assertion in data.assertions],
        steps=[
            Step(
                id=index,
                name=step.name,
                effect=step.effect,
                api_call=ApiCall(
                    url=step.api_call.url,
                    method=step.api_call.method,
                    protocol=step.api_call.protocol,
                    params=step.api_call.params,
                    bearer_token=step.api_call.bearer_token,
                    body=step.api_call.body,
                ),
                status=StepStatusEnum.success,
                assertions=[
                    _assertion_from_create(assertion) for assertion in step.assertions
                ],
            )
            for index, step in enumerate(data.steps, start=1)
        ],
    )


def _assertion_from_create(data: AssertionCreate) -> ResponseAssertion:
    return ResponseAssertion(
        target=data.target,
        operator=data.operator,
        expected=data.expected,
        path=data.path,
    )


def _plan_response(plan: Plan) -> PlanResponse:
    return PlanResponse(
        uuid=plan.uuid,
        name=plan.name,
        description=plan.description,
        execution_mode=plan.execution_mode,
        scheduled_at=plan.scheduled_at.isoformat() if plan.scheduled_at else None,
        tasks=[_task_response(task) for task in plan.tasks],
    )


def _task_response(task: Task) -> TaskResponse:
    return TaskResponse(
        uuid=task.uuid,
        name=task.name,
        description=task.description,
        status=task.status,
        assertions=[_assertion_response(assertion) for assertion in task.assertions],
        steps=[
            StepResponse(
                id=step.id,
                name=step.name,
                url=step.api_call.url,
                status=step.status.name,
                assertions=[
                    _assertion_response(assertion) for assertion in step.assertions
                ],
            )
            for step in task.steps
        ],
    )


def _assertion_response(assertion: ResponseAssertion) -> AssertionResponse:
    return AssertionResponse(
        target=assertion.target,
        operator=assertion.operator,
        expected=assertion.expected,
        path=assertion.path,
    )


def _aware(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value
