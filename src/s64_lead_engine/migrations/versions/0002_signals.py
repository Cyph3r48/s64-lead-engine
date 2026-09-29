"""0002: add signal, signal_evidence, score_breakdown; drop the old lead_reason tables."""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB, UUID

from s64_lead_engine.models import Base

revision = "0002"
down_revision = "0001"
branch_labels = depends_on = None

# 0001 delegates to Base.metadata.create_all, so on a fresh database it already creates the
# current model set (including these tables) and never created lead_reason; on an existing
# 0001 database the reverse holds. Steps are guarded: the end state is identical either way.


def upgrade() -> None:
    PGK = UUID(as_uuid=True)
    tables = set(sa.inspect(op.get_bind()).get_table_names())
    if "signal" not in tables:
        op.create_table(
            "signal",
            sa.Column("id", PGK, primary_key=True),
            sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
            sa.Column("lead_id", PGK, sa.ForeignKey("lead.id"), nullable=False),
            sa.Column("code", sa.String(), nullable=False), sa.Column("role", sa.String(), nullable=False),
            sa.Column("state", sa.String(length=16), nullable=False),
            sa.Column("value", JSONB(), nullable=True),
            sa.Column("confidence", sa.Numeric(5, 4), nullable=True),
            sa.Column("rule_version", sa.String(), nullable=False),
            sa.Column("observed_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        )
        op.create_index("ix_signal_tenant_id", "signal", ["tenant_id"])
        op.create_index("ix_signal_lead_id", "signal", ["lead_id"])
    if "signal_evidence" not in tables:
        op.create_table(
            "signal_evidence",
            sa.Column("signal_id", PGK, sa.ForeignKey("signal.id"), primary_key=True),
            sa.Column("observation_id", PGK, sa.ForeignKey("observation.id"), primary_key=True),
        )
    if "score_breakdown" not in tables:
        op.create_table(
            "score_breakdown",
            sa.Column("id", PGK, primary_key=True),
            sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
            sa.Column("lead_id", PGK, sa.ForeignKey("lead.id"), nullable=False),
            sa.Column("signal_id", PGK, sa.ForeignKey("signal.id"), nullable=False),
            sa.Column("category", sa.String(), nullable=False), sa.Column("reason", sa.String(), nullable=False),
            sa.Column("points", sa.Integer(), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        )
        op.create_index("ix_score_breakdown_tenant_id", "score_breakdown", ["tenant_id"])
        op.create_index("ix_score_breakdown_lead_id", "score_breakdown", ["lead_id"])
    if "lead_reason" in tables:
        op.drop_index("ix_lead_reason_tenant_id", table_name="lead_reason")
        op.drop_index("ix_lead_reason_lead_id", table_name="lead_reason")
        op.drop_table("lead_reason_evidence")
        op.drop_table("lead_reason")


def downgrade() -> None:
    PGK = UUID(as_uuid=True)
    op.drop_index("ix_score_breakdown_lead_id", table_name="score_breakdown")
    op.drop_index("ix_score_breakdown_tenant_id", table_name="score_breakdown")
    op.drop_table("score_breakdown")
    op.drop_table("signal_evidence")
    op.drop_index("ix_signal_lead_id", table_name="signal")
    op.drop_index("ix_signal_tenant_id", table_name="signal")
    op.drop_table("signal")
    # models.py no longer declares the 0001 reason tables, but 0001's downgrade is a metadata drop_all:
    # register them transiently so that step can take them down.
    lead_reason = sa.Table(
        "lead_reason", Base.metadata,
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False, index=True),
        sa.Column("lead_id", PGK, sa.ForeignKey("lead.id"), nullable=False, index=True),
        sa.Column("code", sa.String(), nullable=False), sa.Column("points", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
    )
    lead_reason_evidence = sa.Table(
        "lead_reason_evidence", Base.metadata,
        sa.Column("reason_id", PGK, sa.ForeignKey("lead_reason.id"), primary_key=True),
        sa.Column("observation_id", PGK, sa.ForeignKey("observation.id"), primary_key=True),
    )
    Base.metadata.create_all(bind=op.get_bind(), tables=[lead_reason, lead_reason_evidence])