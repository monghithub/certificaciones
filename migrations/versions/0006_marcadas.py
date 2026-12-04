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
    # Sin reconstruir la tabla: en SQLite, con las claves ajenas activas, borrarla para recrearla eliminaría en cascada
    # las filas que dependen de ella. ALTER TABLE … DROP COLUMN existe desde SQLite 3.35.
    op.execute("ALTER TABLE intento DROP COLUMN marcadas")
