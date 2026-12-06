"""create user table

Revision ID: f0d938924eca
Revises: fe8652aa0ce8
Create Date: 2026-11-14 14:33:50.199787

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# op.create_table(
#         'posts',
#         sa.Column('id', sa.UUID, nullable=False, primary_key=True),
#         sa.Column('title', sa.String(200), nullable=False)
#     )
# revision identifiers, used by Alembic.
revision: str = 'f0d938924eca'
down_revision: Union[str, Sequence[str], None] = 'fe8652aa0ce8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'users',
        sa.Column('id', sa.UUID(as_uuid=True), primary_key=True, server_default=sa.text('gen_random_uuid()')),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('password', sa.String(200), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('users')
    pass
