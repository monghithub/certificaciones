"""preguntas marcadas para revisar en el simulacro

Revision ID: 0006
Revises: 0005
"""
import sqlalchemy as sa
from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("intento") as t:
        t.add_column(sa.Column("marcadas", sa.JSON, nullable=True))


def downgrade():
    with op.batch_alter_table("intento") as t:
        t.drop_column("marcadas")
