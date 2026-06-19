import sqlite3

import msgspec

from domain import Plan, ResponseAssertion, Step, Task


class Sqlite3TaskManager:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def create_task(self, task: Task) -> Task:
        self._insert_task(task, plan_uuid=None)

        return task

    def create_plan(self, plan: Plan) -> Plan:
        self._connection.execute(
            """
            insert into plans (
                uuid,
                name,
                description,
                author_uuid,
                execution_mode,
                scheduled_at,
                executed_at,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(plan.uuid),
                plan.name,
                plan.description,
                str(plan.author.uuid),
                plan.execution_mode.value,
                plan.scheduled_at.isoformat() if plan.scheduled_at else None,
                plan.executed_at.isoformat() if plan.executed_at else None,
                plan.created_at.isoformat(),
                plan.updated_at.isoformat(),
                plan.deleted_at.isoformat() if plan.deleted_at else None,
            ),
        )
        for task in plan.tasks:
            self._insert_task(task, plan_uuid=str(plan.uuid))
        self._connection.commit()

        return plan

    def _insert_task(self, task: Task, plan_uuid: str | None) -> None:
        self._connection.execute(
            """
            insert into tasks (
                uuid,
                plan_uuid,
                name,
                status,
                description,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(task.uuid),
                plan_uuid,
                task.name,
                int(task.status),
                task.description,
                task.created_at.isoformat(),
                task.updated_at.isoformat(),
                task.deleted_at.isoformat() if task.deleted_at is not None else None,
            ),
        )
        self._insert_assertions("task", str(task.uuid), None, task.assertions)
        self._connection.executemany(
            """
            insert into task_steps (
                task_uuid,
                step_id,
                name,
                effect,
                url,
                method,
                protocol,
                params,
                bearer_token,
                body,
                status,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    str(task.uuid),
                    step.id,
                    step.name,
                    step.effect,
                    step.api_call.url,
                    step.api_call.method.value,
                    step.api_call.protocol.value,
                    msgspec.json.encode(step.api_call.params),
                    step.api_call.bearer_token,
                    msgspec.json.encode(step.api_call.body),
                    int(step.status),
                    step.created_at.isoformat(),
                    step.updated_at.isoformat(),
                    (
                        step.deleted_at.isoformat()
                        if step.deleted_at is not None
                        else None
                    ),
                )
                for step in task.steps
            ],
        )
        for step in task.steps:
            self._insert_step_assertions(task, step)
        self._connection.commit()

    def _insert_step_assertions(self, task: Task, step: Step) -> None:
        self._insert_assertions(
            "step",
            str(task.uuid),
            step.id,
            step.assertions,
        )

    def _insert_assertions(
        self,
        owner_type: str,
        owner_uuid: str,
        owner_step_id: int | None,
        assertions: list[ResponseAssertion],
    ) -> None:
        self._connection.executemany(
            """
            insert into response_assertions (
                owner_type,
                owner_uuid,
                owner_step_id,
                target,
                operator,
                expected,
                path,
                created_at,
                updated_at,
                deleted_at
            ) values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    owner_type,
                    owner_uuid,
                    owner_step_id,
                    assertion.target.value,
                    assertion.operator.value,
                    msgspec.json.encode(assertion.expected),
                    assertion.path,
                    assertion.created_at.isoformat(),
                    assertion.updated_at.isoformat(),
                    (
                        assertion.deleted_at.isoformat()
                        if assertion.deleted_at is not None
                        else None
                    ),
                )
                for assertion in assertions
            ],
        )
