"""baseline: an empty schema to build on

base-microimage runs alembic on start and refuses to continue when
alembic/versions is empty, so the first deploy needs a revision to aim at.

Revision ID: 0000
Revises:
Create Date: 2026-12-01 00:00:00
"""

revision = "0000"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    pass


def downgrade():
    pass
