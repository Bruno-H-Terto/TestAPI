import sqlite3

from sqlalchemy import create_engine

from adapters.relational_schema import metadata


def initialize_schema(connection: sqlite3.Connection) -> None:
    engine = create_engine("sqlite://", creator=lambda: connection)
    metadata.create_all(engine)
    connection.commit()
