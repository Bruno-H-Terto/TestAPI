import pytest

pytestmark = pytest.mark.unit


def test_create_account_route(client):
    response = client.post(
        "/accounts",
        json={
            "name": "Ada Lovelace",
            "email": "ada@example.com",
            "password": "secret",
            "bio": "first programmer",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Ada Lovelace"
    assert body["email"] == "ada@example.com"
    assert body["bio"] == "first programmer"
    assert body["has_session"] is False
    assert "password" not in body


def test_create_user_route(client):
    response = client.post(
        "/users",
        json={
            "account": {
                "name": "Grace Hopper",
                "email": "grace@example.com",
                "password": "secret",
                "bio": "compiler pioneer",
            }
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["account"]["email"] == "grace@example.com"


def test_create_organization_route(client):
    response = client.post(
        "/organizations",
        json={
            "organization_code": "ORG-0001",
            "account": {
                "name": "ACME",
                "email": "ops@example.com",
                "password": "secret",
                "bio": "operations",
            },
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["organization_code"] == "ORG-0001"
    assert body["account"]["name"] == "ACME"


def test_create_session_route(client):
    response = client.post(
        "/sessions",
        json={
            "expires_at_timestamp": 9999999999,
            "account": {
                "name": "Session Owner",
                "email": "session@example.com",
                "password": "secret",
                "bio": "",
            },
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["expires_at_timestamp"] == 9999999999
    assert body["number_calls"] == 0
    assert body["token"]


def test_create_plan_route(client):
    response = client.post(
        "/plans",
        json={
            "name": "API health plan",
            "description": "Validate public API behavior",
            "author": {
                "account": {
                    "name": "Plan Owner",
                    "email": "owner@example.com",
                    "password": "secret",
                    "bio": "",
                }
            },
            "tasks": [
                {
                    "name": "Read endpoint",
                    "description": "Validate GET endpoint",
                    "assertions": [
                        {
                            "target": "duration_ms",
                            "operator": "less_than_or_equal",
                            "expected": 500,
                        }
                    ],
                    "steps": [
                        {
                            "name": "fetch resource",
                            "api_call": {
                                "url": "https://api.example.com/resources",
                                "method": "GET",
                                "protocol": "https",
                                "params": {"limit": "10"},
                                "bearer_token": "token",
                            },
                            "assertions": [
                                {
                                    "target": "status_code",
                                    "operator": "equals",
                                    "expected": 200,
                                },
                                {
                                    "target": "response_format",
                                    "operator": "equals",
                                    "expected": "json",
                                },
                            ],
                        }
                    ],
                },
                {
                    "name": "Write endpoint",
                    "steps": [
                        {
                            "name": "create resource",
                            "api_call": {
                                "url": "https://api.example.com/resources",
                                "method": "POST",
                                "protocol": "https",
                                "body": {"name": "sample"},
                            },
                            "assertions": [
                                {
                                    "target": "response_value",
                                    "operator": "contains",
                                    "expected": "sample",
                                    "path": "name",
                                }
                            ],
                        }
                    ],
                },
            ],
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "API health plan"
    assert body["execution_mode"] == "immediate"
    assert len(body["tasks"]) == 2
    assert body["tasks"][0]["assertions"][0]["target"] == "duration_ms"
    assert body["tasks"][0]["steps"][0]["url"] == "https://api.example.com/resources"
    assert body["tasks"][1]["steps"][0]["assertions"][0]["path"] == "name"


def test_route_returns_422_for_invalid_msgspec_payload(client):
    response = client.post("/accounts", json={"email": "missing@example.com"})

    assert response.status_code == 422
    assert "detail" in response.json()
