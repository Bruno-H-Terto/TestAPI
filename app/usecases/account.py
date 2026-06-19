from dataclasses import dataclass
from uuid import uuid4

import msgspec

from app.ports.account_manager import AccountManager
from app.ports.application_model import (
    AccountCreate,
    AccountResponse,
    OrganizationCreate,
    OrganizationResponse,
    UserCreate,
    UserResponse,
)
from app.ports.event_publisher import EventPublisher
from domain import Account, Organization, User


@dataclass(frozen=True, slots=True)
class AccountUseCase:
    account_manager: AccountManager
    event_publisher: EventPublisher

    def create_account(self, data: AccountCreate) -> AccountResponse:
        account = self.account_manager.create_account(_account_from_create(data))
        self.event_publisher.publish("accounts.created", _encode_event(account.uuid))

        return _account_response(account)

    def create_user(self, data: UserCreate) -> UserResponse:
        user = self.account_manager.create_user(
            User(uuid=uuid4(), account=_account_from_create(data.account))
        )
        self.event_publisher.publish("users.created", _encode_event(user.uuid))

        return UserResponse(
            uuid=user.uuid,
            account=(
                _account_response(user.account) if user.account is not None else None
            ),
        )

    def create_organization(self, data: OrganizationCreate) -> OrganizationResponse:
        organization = self.account_manager.create_organization(
            Organization(
                uuid=uuid4(),
                organization_code=data.organization_code,
                account=_account_from_create(data.account),
            )
        )
        self.event_publisher.publish(
            "organizations.created",
            _encode_event(organization.uuid),
        )

        return OrganizationResponse(
            uuid=organization.uuid,
            organization_code=organization.organization_code,
            account=(
                _account_response(organization.account)
                if organization.account is not None
                else None
            ),
        )


def _account_from_create(data: AccountCreate) -> Account:
    return Account(
        uuid=uuid4(),
        name=data.name,
        email=data.email,
        password=data.password,
        bio=data.bio,
    )


def _account_response(account: Account) -> AccountResponse:
    return AccountResponse(
        uuid=account.uuid,
        name=account.name,
        email=account.email,
        bio=account.bio,
        has_session=account.has_session,
    )


def _encode_event(uuid: object) -> bytes:
    return msgspec.json.encode({"uuid": str(uuid)})
