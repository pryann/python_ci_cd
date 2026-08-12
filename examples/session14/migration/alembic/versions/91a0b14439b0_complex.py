"""Complex

Revision ID: 91a0b14439b0
Revises: 902d969b823e
Create Date: 2025-05-06 15:14:23.020929

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '91a0b14439b0'
down_revision: Union[str, None] = '902d969b823e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
