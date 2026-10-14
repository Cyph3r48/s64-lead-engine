"""Initial schema: tenant, campaign, run, business, artifact, observation, lead, reasons.

Revision ID: 0001
Revises:
Create Date: 2026-09-25
"""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB, UUID

from s64_lead_engine.domain import CampaignMode, ObservationState, PrimaryQualifier, RunState

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

# Explicit DDL (D-008): this revision stands alone and no longer follows Base.metadata.
# Keep column order identical to models.py; sa.Enum lengths are model-computed, not hand-set.
PGK = UUID(as_uuid=True)
NOW = sa.text("now()")


def upgrade() -> None:
    op.create_table(
        "tenant",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=NOW, nullable=False),
    )
    op.create_table(
        "campaign",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("pack", sa.String(), nullable=False),
        sa.Column("pack_version", sa.String(), nullable=False),
        sa.Column("primary_qualifier", sa.Enum(PrimaryQualifier, native_enum=False), nullable=False),
        sa.Column("mode", sa.Enum(CampaignMode, native_enum=False), nullable=False),
        sa.Column("spec", JSONB(), nullable=False),
        sa.Column("state", sa.Enum(RunState, native_enum=False), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=NOW, nullable=False),
    )
    op.create_index("ix_campaign_tenant_id", "campaign", ["tenant_id"])
    op.create_table(
        "run",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("campaign_id", PGK, sa.ForeignKey("campaign.id"), nullable=False),
        sa.Column("state", sa.Enum(RunState, native_enum=False), nullable=False),
        sa.Column("counts", JSONB(), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("budget_usd", sa.Numeric(12, 2), server_default=sa.text("0"), nullable=False),
    )
    op.create_index("ix_run_tenant_id", "run", ["tenant_id"])
    op.create_index("ix_run_campaign_id", "run", ["campaign_id"])
    op.create_table(
        "business",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("canonical_domain", sa.String(), nullable=True),
        sa.Column("phone", sa.String(), nullable=True),
        sa.Column("address", JSONB(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=NOW, nullable=False),
    )
    op.create_index("ix_business_tenant_id", "business", ["tenant_id"])
    op.create_table(
        "artifact",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("run_id", PGK, sa.ForeignKey("run.id"), nullable=False),
        sa.Column("source_url", sa.String(), nullable=False),
        sa.Column("final_url", sa.String(), nullable=True),
        sa.Column("retrieved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("http_status", sa.Integer(), nullable=True),
        sa.Column("content_type", sa.String(), nullable=True),
        sa.Column("content_hash", sa.String(), nullable=True),
        sa.Column("storage_key", sa.String(), nullable=True),
        sa.Column("fetch_method", sa.String(), nullable=True),
    )
    op.create_index("ix_artifact_tenant_id", "artifact", ["tenant_id"])
    op.create_index("ix_artifact_run_id", "artifact", ["run_id"])
    op.create_table(
        "observation",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("business_id", PGK, sa.ForeignKey("business.id"), nullable=False),
        sa.Column("run_id", PGK, sa.ForeignKey("run.id"), nullable=False),
        sa.Column("artifact_id", PGK, sa.ForeignKey("artifact.id"), nullable=False),
        sa.Column("kind", sa.String(), nullable=False),
        sa.Column("state", sa.Enum(ObservationState, native_enum=False), nullable=False),
        sa.Column("value", JSONB(), nullable=True),
        sa.Column("coverage", JSONB(), nullable=True),
        sa.Column("detector_version", sa.String(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=NOW, nullable=False),
        sa.CheckConstraint("state <> 'ABSENT' OR coverage IS NOT NULL", name="ck_observation_absent_requires_coverage"),
    )
    op.create_index("ix_observation_tenant_id", "observation", ["tenant_id"])
    op.create_index("ix_observation_business_id", "observation", ["business_id"])
    op.create_index("ix_observation_run_id", "observation", ["run_id"])
    op.create_table(
        "lead",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("run_id", PGK, sa.ForeignKey("run.id"), nullable=False),
        sa.Column("business_id", PGK, sa.ForeignKey("business.id"), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False),
        sa.Column("scorecard_version", sa.String(), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_lead_tenant_id", "lead", ["tenant_id"])
    op.create_index("ix_lead_run_id", "lead", ["run_id"])
    op.create_index("ix_lead_business_id", "lead", ["business_id"])
    op.create_table(
        "lead_reason",
        sa.Column("id", PGK, primary_key=True),
        sa.Column("tenant_id", PGK, sa.ForeignKey("tenant.id"), nullable=False),
        sa.Column("lead_id", PGK, sa.ForeignKey("lead.id"), nullable=False),
        sa.Column("code", sa.String(), nullable=False),
        sa.Column("points", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=NOW, nullable=False),
    )
    op.create_index("ix_lead_reason_tenant_id", "lead_reason", ["tenant_id"])
    op.create_index("ix_lead_reason_lead_id", "lead_reason", ["lead_id"])
    op.create_table(
        "lead_reason_evidence",
        sa.Column("reason_id", PGK, sa.ForeignKey("lead_reason.id"), primary_key=True),
        sa.Column("observation_id", PGK, sa.ForeignKey("observation.id"), primary_key=True),
    )


def downgrade() -> None:
    # Reverse upgrade() order: evidence FKs to lead_reason and observation must go first.
    op.drop_table("lead_reason_evidence")
    op.drop_index("ix_lead_reason_lead_id", table_name="lead_reason")
    op.drop_index("ix_lead_reason_tenant_id", table_name="lead_reason")
    op.drop_table("lead_reason")
    op.drop_index("ix_lead_business_id", table_name="lead")
    op.drop_index("ix_lead_run_id", table_name="lead")
    op.drop_index("ix_lead_tenant_id", table_name="lead")
    op.drop_table("lead")
    op.drop_index("ix_observation_run_id", table_name="observation")
    op.drop_index("ix_observation_business_id", table_name="observation")
    op.drop_index("ix_observation_tenant_id", table_name="observation")
    op.drop_table("observation")
    op.drop_index("ix_artifact_run_id", table_name="artifact")
    op.drop_index("ix_artifact_tenant_id", table_name="artifact")
    op.drop_table("artifact")
    op.drop_index("ix_business_tenant_id", table_name="business")
    op.drop_table("business")
    op.drop_index("ix_run_campaign_id", table_name="run")
    op.drop_index("ix_run_tenant_id", table_name="run")
    op.drop_table("run")
    op.drop_index("ix_campaign_tenant_id", table_name="campaign")
    op.drop_table("campaign")
    op.drop_table("tenant")