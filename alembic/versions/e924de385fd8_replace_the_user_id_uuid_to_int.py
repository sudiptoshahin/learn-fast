"""replace the user id uuid to int

Revision ID: e924de385fd8
Revises: f0d938924eca
Create Date: 2026-11-14 14:45:11.353019

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e924de385fd8'
down_revision: Union[str, Sequence[str], None] = 'f0d938924eca'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Dropping the column also drops its primary key constraint
    op.drop_column('users', 'id')
    op.execute("ALTER TABLE users ADD COLUMN id SERIAL PRIMARY KEY")


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users', 'id')
    op.execute("ALTER TABLE users ADD COLUMN id UUID PRIMARY KEY DEFAULT gen_random_uuid()")