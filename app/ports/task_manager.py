from typing import Protocol

from domain import Plan, Task


class TaskManager(Protocol):
    def create_task(self, task: Task) -> Task: ...

    def create_plan(self, plan: Plan) -> Plan: ...
