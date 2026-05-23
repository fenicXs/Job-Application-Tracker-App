"""add apply_url and source fields

Revision ID: 07cd4cdaf3ba
Revises: 3a22086f3cfb
Create Date: 2026-05-03 23:07:54.691590

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '07cd4cdaf3ba'
down_revision: Union[str, None] = '3a22086f3cfb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('applications', sa.Column('apply_url', sa.String(), nullable=True))
    op.add_column('applications', sa.Column('source', sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column('applications', 'source')
    op.drop_column('applications', 'apply_url')
