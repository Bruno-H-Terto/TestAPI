import pytest
from sqlalchemy import text


pytestmark = [pytest.mark.integration, pytest.mark.sqlite]


def test_sqlite_engine_executes_statement(sqlite_engine):
    with sqlite_engine.connect() as connection:
        result = connection.execute(text("select 1")).scalar_one()

    assert result == 1
