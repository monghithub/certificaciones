"""versión de sesión del usuario: al cambiar la contraseña se invalidan las sesiones abiertas

Revision ID: 0007
Revises: 0006
"""
import sqlalchemy as sa
from alembic import op

revision = "0007"
down_revision = "0006"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("usuario", sa.Column("sesion_version", sa.Integer, nullable=False, server_default="0"))


def downgrade():
    # Sin reconstruir la tabla: en SQLite, con las claves ajenas activas, borrarla para recrearla eliminaría en cascada
    # las filas que dependen de ella. ALTER TABLE … DROP COLUMN existe desde SQLite 3.35.
    op.execute("ALTER TABLE usuario DROP COLUMN sesion_version")
