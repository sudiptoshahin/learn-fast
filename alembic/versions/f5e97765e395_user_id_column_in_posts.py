"""user_id column in posts

Revision ID: f5e97765e395
Revises: 0a92f60d881d
Create Date: 2026-12-06 13:06:48.611756

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f5e97765e395'
down_revision: Union[str, Sequence[str], None] = '0a92f60d881d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    #     op.add_column(
    #     'posts', 
    #     sa.Column('content', sa.String(255), nullable=False)
    # )
    op.add_column(
        'posts',
        sa.Column('owner_id', sa.Integer(), nullable=False)
    )
    op.create_foreign_key(
        'fk_posts_owner_id_users',
        source_table='posts',
        referent_table='users',
        local_cols=['owner_id'],
        remote_cols=['id'],
        ondelete='CASCADE'
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('fk_posts_owner_id_users', 'posts', type='foreignkey')
    op.drop_column('posts', 'owner_id')
    pass
