"""conversaciones borradas pendientes de olvidar en el trabajador

Revision ID: 0004
Revises: 0003
"""
import sqlalchemy as sa
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "consulta_olvido",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("consulta_id", sa.Integer, nullable=False),
        sa.Column("curso", sa.String(64), nullable=False),
        sa.Column("pregunta_id", sa.String(64), nullable=False),
        sa.Column("texto", sa.Text, nullable=False),
        sa.Column("sesion_claude", sa.String(64), nullable=True),
        sa.Column("creado", sa.DateTime, nullable=False),
    )


def downgrade():
    op.drop_table("consulta_olvido")
