from pymongo.collection import Collection

from domain import Plan, Task


class MongoTaskManager:
    def __init__(self, collection: Collection):
        self._collection = collection

    def create_task(self, task: Task) -> Task:
        self._collection.insert_one(_task_document(task))

        return task

    def create_plan(self, plan: Plan) -> Plan:
        self._collection.insert_one(
            {
                "_id": str(plan.uuid),
                "uuid": str(plan.uuid),
                "name": plan.name,
                "description": plan.description,
                "author_uuid": str(plan.author.uuid),
                "execution_mode": plan.execution_mode.value,
                "scheduled_at": plan.scheduled_at,
                "executed_at": plan.executed_at,
                "tasks": [_task_document(task) for task in plan.tasks],
                "created_at": plan.created_at,
                "updated_at": plan.updated_at,
                "deleted_at": plan.deleted_at,
            }
        )

        return plan


def _task_document(task: Task) -> dict[str, object]:
    return {
        "uuid": str(task.uuid),
        "name": task.name,
        "description": task.description,
        "status": int(task.status),
        "assertions": [
            {
                "target": assertion.target.value,
                "operator": assertion.operator.value,
                "expected": assertion.expected,
                "path": assertion.path,
            }
            for assertion in task.assertions
        ],
        "steps": [
            {
                "id": step.id,
                "name": step.name,
                "effect": step.effect,
                "api_call": {
                    "url": step.api_call.url,
                    "method": step.api_call.method.value,
                    "protocol": step.api_call.protocol.value,
                    "params": step.api_call.params,
                    "bearer_token": step.api_call.bearer_token,
                    "body": step.api_call.body,
                },
                "status": int(step.status),
                "assertions": [
                    {
                        "target": assertion.target.value,
                        "operator": assertion.operator.value,
                        "expected": assertion.expected,
                        "path": assertion.path,
                    }
                    for assertion in step.assertions
                ],
                "created_at": step.created_at,
                "updated_at": step.updated_at,
                "deleted_at": step.deleted_at,
            }
            for step in task.steps
        ],
        "created_at": task.created_at,
        "updated_at": task.updated_at,
        "deleted_at": task.deleted_at,
    }
