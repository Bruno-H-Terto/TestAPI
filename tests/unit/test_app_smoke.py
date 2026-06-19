import pytest


pytestmark = pytest.mark.unit


def test_app_uses_test_settings(app):
    assert app.version == "0.1.0-test"


def test_client_starts_lifespan(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["version"] == "0.1.0-test"
