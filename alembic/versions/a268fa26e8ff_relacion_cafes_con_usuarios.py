"""relacion cafes con usuarios

Revision ID: a268fa26e8ff
Revises: 5c5977c95098
Create Date: 2027-01-01 02:15:48.450695

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a268fa26e8ff'
down_revision: Union[str, Sequence[str], None] = '5c5977c95098'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('cafes') as batch_op:
        batch_op.add_column(sa.Column('usuario_id', sa.Integer(), nullable=True))
        batch_op.create_foreign_key('fk_cafes_usuario', 'usuarios', ['usuario_id'], ['id'])

def downgrade() -> None:
    with op.batch_alter_table('cafes') as batch_op:
        batch_op.drop_constraint('fk_cafes_usuario', type_='foreignkey')
        batch_op.drop_column('usuario_id')
