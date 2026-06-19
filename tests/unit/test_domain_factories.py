import pytest

from domain.entities.account import Account, User
from domain.entities.task import StatusEnum, Task
from tests.factories import AccountFactory, TaskFactory, UserFactory

pytestmark = pytest.mark.unit


def test_user_factory_builds_user_with_account_reference():
    user = UserFactory()

    assert isinstance(user, User)
    assert isinstance(user.account, Account)


def test_account_factory_builds_account_with_roles():
    account = AccountFactory()

    assert isinstance(account, Account)
    assert account.roles
    assert "password" not in repr(account)


def test_task_factory_builds_enqueued_task_with_steps():
    task = TaskFactory()

    assert isinstance(task, Task)
    assert task.status is StatusEnum.enqueued
    assert task.steps
