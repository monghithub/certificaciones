"""correo opcional y único del usuario, para entrar con el correo que identifica el proxy

Revision ID: 0008
Revises: 0007
"""
import sqlalchemy as sa
from alembic import op

revision = "0008"
down_revision = "0007"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("usuario", sa.Column("email", sa.String(254), nullable=True))
    op.create_index("ix_usuario_email", "usuario", ["email"], unique=True)


def downgrade():
    op.drop_index("ix_usuario_email", "usuario")
    # Sin reconstruir la tabla (borraría en cascada sus filas dependientes): ALTER TABLE … DROP COLUMN.
    op.execute("ALTER TABLE usuario DROP COLUMN email")
