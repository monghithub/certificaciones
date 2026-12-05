"""incidencias que comunican los usuarios

Revision ID: 0009
Revises: 0008
"""
import sqlalchemy as sa
from alembic import op

revision = "0009"
down_revision = "0008"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "incidencia",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("usuario_id", sa.Integer, sa.ForeignKey("usuario.id", ondelete="SET NULL"), nullable=True),
        sa.Column("curso", sa.String(64), nullable=True),
        sa.Column("url", sa.String(500), nullable=False),
        sa.Column("titulo", sa.String(200), nullable=False),
        sa.Column("pregunta_id", sa.String(64), nullable=True),
        sa.Column("tipo", sa.String(16), nullable=False),
        sa.Column("texto", sa.Text, nullable=False),
        sa.Column("cita", sa.Text, nullable=True),
        sa.Column("estado", sa.String(16), nullable=False),
        sa.Column("nota", sa.Text, nullable=True),
        sa.Column("creada", sa.DateTime, nullable=False),
        sa.Column("actualizada", sa.DateTime, nullable=False),
    )
    op.create_index("ix_incidencia_usuario_id", "incidencia", ["usuario_id"])
    op.create_index("ix_incidencia_estado", "incidencia", ["estado"])


def downgrade():
    op.drop_table("incidencia")
