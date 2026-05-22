"""prompt analysis mvp tables

Revision ID: 0002_prompt_analysis_mvp
Revises: 0001_core_schema
Create Date: 2026-05-22 20:59:00.000000
"""

from alembic import op
import sqlalchemy as sa

revision = "0002_prompt_analysis_mvp"
down_revision = "0001_core_schema"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("request_traces", sa.Column(
        "session_id", sa.String(length=128)))
    op.add_column("request_traces", sa.Column("total_tokens", sa.Integer()))
    op.add_column("request_traces", sa.Column("pinned_tokens", sa.Integer()))
    op.add_column("request_traces", sa.Column(
        "target_token_budget", sa.Integer()))
    op.add_column("request_traces", sa.Column(
        "budget_utilization", sa.Float()))
    op.add_column("request_traces", sa.Column(
        "tokenizer", sa.String(length=32)))
    op.add_column("request_traces", sa.Column("total_cost", sa.Float()))
    op.add_column("request_traces", sa.Column("warnings", sa.JSON()))

    op.create_table(
        "prompt_components",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "trace_id",
            sa.String(length=36),
            sa.ForeignKey("request_traces.id"),
            nullable=False,
        ),
        sa.Column(
            "organization_id",
            sa.String(length=36),
            sa.ForeignKey("organizations.id"),
            nullable=False,
        ),
        sa.Column(
            "project_id",
            sa.String(length=36),
            sa.ForeignKey("projects.id"),
            nullable=False,
        ),
        sa.Column("component_type", sa.String(length=32), nullable=False),
        sa.Column("source", sa.String(length=128)),
        sa.Column("token_count", sa.Integer(), nullable=False),
        sa.Column("pinned", sa.Boolean(), nullable=False,
                  server_default=sa.text("false")),
        sa.Column("cost", sa.Float()),
        sa.Column("tokenizer", sa.String(length=32)),
        sa.Column("raw_text", sa.Text()),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
    )
    op.create_index("ix_prompt_components_trace_id",
                    "prompt_components", ["trace_id"])
    op.create_index(
        "ix_prompt_components_org_id", "prompt_components", ["organization_id"]
    )
    op.create_index(
        "ix_prompt_components_project_id", "prompt_components", ["project_id"]
    )


def downgrade() -> None:
    op.drop_index("ix_prompt_components_project_id",
                  table_name="prompt_components")
    op.drop_index("ix_prompt_components_org_id",
                  table_name="prompt_components")
    op.drop_index("ix_prompt_components_trace_id",
                  table_name="prompt_components")
    op.drop_table("prompt_components")

    op.drop_column("request_traces", "warnings")
    op.drop_column("request_traces", "total_cost")
    op.drop_column("request_traces", "tokenizer")
    op.drop_column("request_traces", "budget_utilization")
    op.drop_column("request_traces", "target_token_budget")
    op.drop_column("request_traces", "pinned_tokens")
    op.drop_column("request_traces", "total_tokens")
    op.drop_column("request_traces", "session_id")
