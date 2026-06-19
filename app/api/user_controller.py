from fastapi import APIRouter, Request, status

from app.api.msgspec_http import decode_request, json_response
from app.ports.application_model import (
    AccountCreate,
    OrganizationCreate,
    UserCreate,
)

router = APIRouter()


@router.post("/accounts")
async def create_account(request: Request):
    data = await decode_request(request, AccountCreate)
    account = request.app.state.account_use_case.create_account(data)

    return json_response(account, status.HTTP_201_CREATED)


@router.post("/users")
async def create_user(request: Request):
    data = await decode_request(request, UserCreate)
    user = request.app.state.account_use_case.create_user(data)

    return json_response(user, status.HTTP_201_CREATED)


@router.post("/organizations")
async def create_organization(request: Request):
    data = await decode_request(request, OrganizationCreate)
    organization = request.app.state.account_use_case.create_organization(data)

    return json_response(organization, status.HTTP_201_CREATED)
