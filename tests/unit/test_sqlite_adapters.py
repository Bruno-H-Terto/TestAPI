import sqlite3
from typing import cast

import pytest

from adapters.account_manager import Sqlite3AccountManager
from adapters.session_manager import Sqlite3SessionManager
from adapters.sqlite_schema import initialize_schema
from adapters.task_manager import Sqlite3TaskManager
from domain import Step, Task
from tests.factories import (
    AccountFactory,
    OrganizationFactory,
    PlanFactory,
    SessionFactory,
    TaskFactory,
    UserFactory,
)

pytestmark = pytest.mark.unit


@pytest.fixture
def sqlite_connection():
    connection = sqlite3.connect(":memory:")
    initialize_schema(connection)
    try:
        yield connection
    finally:
        connection.close()


def test_sqlite_account_manager_persists_account(sqlite_connection):
    account = AccountFactory()
    manager = Sqlite3AccountManager(sqlite_connection)

    manager.create_account(account)

    row = sqlite_connection.execute(
        "select uuid, email from accounts where uuid = ?",
        (str(account.uuid),),
    ).fetchone()
    assert row == (str(account.uuid), account.email)


def test_sqlite_account_manager_persists_user_and_organization(sqlite_connection):
    user = UserFactory()
    organization = OrganizationFactory()
    manager = Sqlite3AccountManager(sqlite_connection)

    manager.create_user(user)
    manager.create_organization(organization)

    user_row = sqlite_connection.execute(
        "select uuid, account_uuid from users where uuid = ?",
        (str(user.uuid),),
    ).fetchone()
    organization_query = """
        select uuid, organization_code, account_uuid
        from organizations
        where uuid = ?
    """
    organization_row = sqlite_connection.execute(
        organization_query,
        (str(organization.uuid),),
    ).fetchone()
    assert user_row == (str(user.uuid), str(user.account.uuid))
    assert organization_row == (
        str(organization.uuid),
        organization.organization_code,
        str(organization.account.uuid),
    )


def test_sqlite_session_manager_persists_and_authorizes_session(sqlite_connection):
    account = AccountFactory()
    session = SessionFactory()
    manager = Sqlite3SessionManager(sqlite_connection)

    manager.create(account, session)

    row = sqlite_connection.execute(
        "select token, account_uuid from sessions where token = ?",
        (str(session.token),),
    ).fetchone()
    authorized_account = AccountFactory(uuid=account.uuid, session=session)
    assert row == (str(session.token), str(account.uuid))
    assert manager.authorized(authorized_account) is True


def test_sqlite_task_manager_persists_task_and_steps(sqlite_connection):
    task: Task = TaskFactory()
    manager = Sqlite3TaskManager(sqlite_connection)

    manager.create_task(task)

    task_row = sqlite_connection.execute(
        "select uuid, name from tasks where uuid = ?",
        (str(task.uuid),),
    ).fetchone()
    step_rows = sqlite_connection.execute(
        "select step_id, name from task_steps where task_uuid = ? order by step_id",
        (str(task.uuid),),
    ).fetchall()
    assert task_row == (str(task.uuid), task.name)
    steps = cast("list[Step]", task.steps)
    assert step_rows == [(step.id, step.name) for step in steps]


def test_sqlite_task_manager_persists_plan_with_tasks_and_assertions(
    sqlite_connection,
):
    plan = PlanFactory(tasks=[TaskFactory(), TaskFactory()])
    manager = Sqlite3TaskManager(sqlite_connection)

    manager.create_plan(plan)

    plan_row = sqlite_connection.execute(
        "select uuid, execution_mode from plans where uuid = ?",
        (str(plan.uuid),),
    ).fetchone()
    task_count = sqlite_connection.execute(
        "select count(*) from tasks where plan_uuid = ?",
        (str(plan.uuid),),
    ).fetchone()[0]
    assertion_count = sqlite_connection.execute(
        "select count(*) from response_assertions",
    ).fetchone()[0]

    assert plan_row == (str(plan.uuid), plan.execution_mode.value)
    assert task_count == 2
    assert assertion_count > 0
