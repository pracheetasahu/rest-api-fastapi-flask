"""add last few columns to posts table

Revision ID: c7baee9aeb8c
Revises: 24d2fc41b1dc
Create Date: 2026-12-19 01:17:58.554258

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c7baee9aeb8c'
down_revision: Union[str, Sequence[str], None] = '24d2fc41b1dc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts', sa.Column(
       'published', sa.Boolean(), nullable=False, server_default='TRUE'),)
    op.add_column('posts', sa.Column(
       'created_at', sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text
       ('NOW()')),)
    pass


def downgrade():
    op.drop_column('posts', 'published')
    op.drop_column('posts', 'created_at')
    pass
