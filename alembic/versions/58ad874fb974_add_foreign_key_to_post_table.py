"""add foreign key to post table

Revision ID: 58ad874fb974
Revises: 183e0ffa1f4e
Create Date: 2026-12-18 19:09:34.943179

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '58ad874fb974'
down_revision: Union[str, Sequence[str], None] = '183e0ffa1f4e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key('post_users_fk', source_table="posts", referent_table="users",
    local_cols=['owner_id'], remote_cols=['id'], ondelete="CASCADE")
    pass


def downgrade():
    op.drop_constraint('post_users_fk', table_name = "posts")
    op.drop_column('posts', 'owner_id')
    pass
