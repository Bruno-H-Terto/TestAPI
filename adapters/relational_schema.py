from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    LargeBinary,
    MetaData,
    String,
    Table,
    Text,
)

metadata = MetaData()

accounts = Table(
    "accounts",
    metadata,
    Column("uuid", String, primary_key=True),
    Column("name", String, nullable=False),
    Column("email", String, nullable=False),
    Column("password", String, nullable=False),
    Column("bio", Text, nullable=False),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

users = Table(
    "users",
    metadata,
    Column("uuid", String, primary_key=True),
    Column("account_uuid", String, ForeignKey("accounts.uuid")),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

organizations = Table(
    "organizations",
    metadata,
    Column("uuid", String, primary_key=True),
    Column("organization_code", String, nullable=False),
    Column("account_uuid", String, ForeignKey("accounts.uuid")),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

sessions = Table(
    "sessions",
    metadata,
    Column("token", String, primary_key=True),
    Column("account_uuid", String, ForeignKey("accounts.uuid"), nullable=False),
    Column("expires_at_timestamp", Integer, nullable=False),
    Column("number_calls", Integer, nullable=False),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

plans = Table(
    "plans",
    metadata,
    Column("uuid", String, primary_key=True),
    Column("name", String, nullable=False),
    Column("description", Text, nullable=False),
    Column("author_uuid", String),
    Column("execution_mode", String, nullable=False),
    Column("scheduled_at", String),
    Column("executed_at", String),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

tasks = Table(
    "tasks",
    metadata,
    Column("uuid", String, primary_key=True),
    Column("plan_uuid", String, ForeignKey("plans.uuid")),
    Column("name", String, nullable=False),
    Column("status", Integer, nullable=False),
    Column("description", Text),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

task_steps = Table(
    "task_steps",
    metadata,
    Column("task_uuid", String, ForeignKey("tasks.uuid"), primary_key=True),
    Column("step_id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("effect", Text),
    Column("url", Text, nullable=False),
    Column("method", String, nullable=False),
    Column("protocol", String, nullable=False),
    Column("params", Text, nullable=False),
    Column("bearer_token", Text),
    Column("body", Text, nullable=False),
    Column("status", Integer, nullable=False),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

response_assertions = Table(
    "response_assertions",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("owner_type", String, nullable=False),
    Column("owner_uuid", String, nullable=False),
    Column("owner_step_id", Integer),
    Column("target", String, nullable=False),
    Column("operator", String, nullable=False),
    Column("expected", Text),
    Column("path", Text),
    Column("created_at", String, nullable=False),
    Column("updated_at", String, nullable=False),
    Column("deleted_at", String),
)

cache_entries = Table(
    "cache_entries",
    metadata,
    Column("key", String, primary_key=True),
    Column("value", LargeBinary, nullable=False),
    Column("expires_in_seconds", Integer),
)
