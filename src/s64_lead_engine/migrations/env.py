"""Alembic environment: database URL from settings, schema metadata from the models."""

from alembic import context
from sqlalchemy import create_engine

from s64_lead_engine.models import Base
from s64_lead_engine.settings import Settings

config = context.config
target_metadata = Base.metadata

# ponytail: offline SQL generation (alembic upgrade --sql) is unused; add
# run_migrations_offline back when someone needs it.
engine = create_engine(Settings().database_url)
with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()
engine.dispose()