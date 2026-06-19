import pytest

from domain.entities.account import Account
from tests.factories.domain import (
    AccountFactory,
    OrganizationFactory,
    SessionFactory,
    UserFactory,
)

pytestmark = pytest.mark.unit


def test_account_have_an_session():
    session = SessionFactory.create()
    account: Account = AccountFactory.create(session=session)

    assert account.session == session
    assert account.has_session


def test_user_points_to_account():
    account = AccountFactory.create()
    user = UserFactory.create(account=account)

    assert user.account == account


def test_organization_points_to_account():
    account = AccountFactory.create()
    organization = OrganizationFactory.create(account=account)

    assert organization.account == account
