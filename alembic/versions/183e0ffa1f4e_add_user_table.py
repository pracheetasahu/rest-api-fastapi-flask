"""add user table

Revision ID: 183e0ffa1f4e
Revises: ac85a191c487
Create Date: 2026-12-18 18:37:00.603661

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '183e0ffa1f4e'
down_revision: Union[str, Sequence[str], None] = 'ac85a191c487'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
