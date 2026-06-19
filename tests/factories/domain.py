from datetime import datetime, timedelta
from uuid import uuid4

import factory

from domain.entities.account import Account, Organization, Role, Session, User
from domain.entities.task import Plan, StatusEnum, Step, StepStatusEnum, Task


class RoleFactory(factory.Factory):
    class Meta:
        model = Role

    uuid = factory.LazyFunction(uuid4)
    name = factory.Sequence(lambda index: f"role-{index}")


class SessionFactory(factory.Factory):
    class Meta:
        model = Session

    expires_at_timestamp = factory.LazyFunction(
        lambda: int((datetime.now() + timedelta(hours=1)).timestamp())
    )


class AccountFactory(factory.Factory):
    class Meta:
        model = Account

    uuid = factory.LazyFunction(uuid4)
    name = factory.Faker("name")
    email = factory.Faker("email")
    password = factory.Faker("password")
    bio = factory.Faker("sentence")
    roles = factory.LazyFunction(lambda: [RoleFactory()])
    session = factory.SubFactory(SessionFactory)


class UserFactory(factory.Factory):
    class Meta:
        model = User

    uuid = factory.LazyFunction(uuid4)
    account = factory.SubFactory(AccountFactory)


class OrganizationFactory(factory.Factory):
    class Meta:
        model = Organization

    uuid = factory.LazyFunction(uuid4)
    organization_code = factory.Sequence(lambda index: f"ORG-{index:04d}")
    account = factory.SubFactory(AccountFactory)


class StepFactory(factory.Factory):
    class Meta:
        model = Step

    id = factory.Sequence(lambda index: index + 1)
    name = factory.Sequence(lambda index: f"step-{index}")
    effect = factory.Faker("sentence")
    status = StepStatusEnum.success


class TaskFactory(factory.Factory):
    class Meta:
        model = Task

    name = factory.Sequence(lambda index: f"task-{index}")
    description = factory.Faker("sentence")
    status = StatusEnum.enqueued
    steps = factory.LazyFunction(lambda: [StepFactory()])


class PlanFactory(factory.Factory):
    class Meta:
        model = Plan

    uuid = factory.LazyFunction(uuid4)
    name = factory.Sequence(lambda index: f"plan-{index}")
    description = factory.Faker("sentence")
    author = factory.SubFactory(UserFactory)
    executed_at = factory.LazyFunction(datetime.now)
