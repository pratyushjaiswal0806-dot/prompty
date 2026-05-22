"""merge migration head

Revision ID: 2bbb0df5a434
Revises: 0001_core_schema, 8168ff4a32d4
Create Date: 2026-05-22 12:59:10.965776
"""

from alembic import op
import sqlalchemy as sa


revision = '2bbb0df5a434'
down_revision = ('0001_core_schema', '8168ff4a32d4')
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
