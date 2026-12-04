"""fecha de cada respuesta, para el repaso espaciado

Revision ID: 0005
Revises: 0004
"""
import sqlalchemy as sa
from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("intento_respuesta") as t:
        t.add_column(sa.Column("respondida", sa.DateTime, nullable=True))


def downgrade():
    with op.batch_alter_table("intento_respuesta") as t:
        t.drop_column("respondida")
