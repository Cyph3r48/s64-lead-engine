"""Initial schema: tenant, campaign, run, business, artifact, observation, lead, reasons.

Revision ID: 0001
Revises:
Create Date: 2026-09-25
"""

from alembic import op

from s64_lead_engine.models import Base

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

# ponytail: the initial migration delegates to the model metadata so the schema has one
# source of truth and cannot drift from models.py. Later migrations must be explicit
# op.* DDL (autogenerate them against this baseline).
def upgrade() -> None:
    Base.metadata.create_all(bind=op.get_bind())


def downgrade() -> None:
    Base.metadata.drop_all(bind=op.get_bind())