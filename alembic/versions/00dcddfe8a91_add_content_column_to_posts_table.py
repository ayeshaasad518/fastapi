"""add content column to posts table

Revision ID: 00dcddfe8a91
Revises: eae4dfc2d958
Create Date: 2026-01-05 21:47:25.143308

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '00dcddfe8a91'
down_revision: Union[str, Sequence[str], None] = 'eae4dfc2d958'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
