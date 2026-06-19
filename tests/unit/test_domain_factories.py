import pytest

from domain.entities.profile import Profile, User
from domain.entities.task import StatusEnum, Task
from tests.factories import ProfileFactory, TaskFactory, UserFactory


pytestmark = pytest.mark.unit


def test_user_factory_builds_user_with_profile_reference():
    user = UserFactory()

    assert isinstance(user, User)
    assert user.profile_id is not None
    assert "password" not in repr(user)


def test_profile_factory_builds_profile_with_roles():
    profile = ProfileFactory()

    assert isinstance(profile, Profile)
    assert profile.roles


def test_task_factory_builds_enqueued_task_with_steps():
    task = TaskFactory()

    assert isinstance(task, Task)
    assert task.status is StatusEnum.enqueued
    assert task.steps
