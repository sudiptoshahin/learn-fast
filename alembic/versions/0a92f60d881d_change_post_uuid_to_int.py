"""change post uuid to int

Revision ID: 0a92f60d881d
Revises: e924de385fd8
Create Date: 2026-11-14 14:51:24.502206

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0a92f60d881d'
down_revision: Union[str, Sequence[str], None] = 'e924de385fd8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.drop_column('posts', 'id')
    op.execute('ALTER TABLE posts ADD COLUMN id SERIAL PRIMARY KEY')


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'id')
    op.execute('ALTER TABLE posts ADD COLUMN id UUID PRIMARY KEY DEFAULT gen_random_uuid()')
