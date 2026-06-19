from dataclasses import FrozenInstanceError
from datetime import datetime
from uuid import UUID

import pytest

from domain.entities.task import (
    AssertionTarget,
    PlanExecutionMode,
    StatusEnum,
    StepStatusEnum,
)
from tests.factories import (
    AccountFactory,
    OrganizationFactory,
    PlanFactory,
    SessionFactory,
    StepFactory,
    TaskFactory,
    UserFactory,
)

pytestmark = pytest.mark.unit


def test_account_reports_when_it_has_no_session():
    account = AccountFactory(session=None)

    assert account.session is None
    assert account.has_session is False


def test_account_reports_when_it_has_session():
    session = SessionFactory()
    account = AccountFactory(session=session)

    assert account.session is session
    assert account.has_session is True


def test_account_keeps_password_out_of_repr():
    account = AccountFactory(password="super-secret")

    assert "super-secret" not in repr(account)
    assert "password" not in repr(account)


def test_user_and_organization_reference_account_entity():
    account = AccountFactory()
    user = UserFactory(account=account)
    organization = OrganizationFactory(account=account)

    assert user.account is account
    assert organization.account is account


def test_session_creates_token_and_starts_without_calls():
    session = SessionFactory()

    assert isinstance(session.token, UUID)
    assert session.number_calls == 0


def test_common_fields_are_created_for_entities():
    account = AccountFactory()

    assert isinstance(account.created_at, datetime)
    assert isinstance(account.updated_at, datetime)
    assert account.deleted_at is None


def test_entities_are_immutable_after_creation():
    account = AccountFactory()

    with pytest.raises(FrozenInstanceError):
        account.email = "other@example.com"


def test_task_keeps_status_and_ordered_steps():
    first_step = StepFactory(id=1, status=StepStatusEnum.success)
    second_step = StepFactory(id=2, status=StepStatusEnum.failed)
    task = TaskFactory(status=StatusEnum.processing, steps=[first_step, second_step])

    assert task.status is StatusEnum.processing
    assert task.steps == [first_step, second_step]


def test_task_and_steps_keep_response_assertions():
    step = StepFactory()
    task = TaskFactory(steps=[step])

    assert task.assertions
    assert step.assertions
    assert task.assertions[0].target is AssertionTarget.status_code
    assert step.assertions[0].target is AssertionTarget.status_code


def test_plan_groups_multiple_tasks_for_immediate_execution():
    first_task = TaskFactory(name="first")
    second_task = TaskFactory(name="second")
    plan = PlanFactory(tasks=[first_task, second_task])

    assert plan.execution_mode is PlanExecutionMode.immediate
    assert plan.scheduled_at is None
    assert plan.tasks == [first_task, second_task]


def test_plan_author_is_a_user_entity():
    user = UserFactory()
    plan = PlanFactory(author=user)

    assert plan.author is user
    assert plan.author.account is user.account
