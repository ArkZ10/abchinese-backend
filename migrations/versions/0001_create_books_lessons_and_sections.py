"""create books lessons and sections

Revision ID: 0001
Revises: 
Create Date: 2026-11-17 03:25:35.814357

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0001'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(sa.text("""
        CREATE TABLE books (
            id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            title TEXT NOT NULL,
            volume INTEGER CHECK (volume > 0)
        )
    """))
    op.execute(sa.text("""
        CREATE TABLE lessons (
            id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            book_id BIGINT NOT NULL REFERENCES books(id),
            lesson_number INTEGER NOT NULL CHECK (lesson_number > 0),
            title TEXT NOT NULL,
            content JSONB NOT NULL DEFAULT '{}'::jsonb,
            UNIQUE (book_id, lesson_number)
        )
    """))
    op.execute(sa.text("""
        CREATE TABLE sections (
            id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            lesson_id BIGINT NOT NULL REFERENCES lessons(id),
            title TEXT NOT NULL,
            type TEXT NOT NULL
                CHECK (type IN ('dialogue', 'vocabulary', 'grammar', 'activity')),
            position INTEGER NOT NULL CHECK (position > 0),
            content JSONB NOT NULL DEFAULT '{}'::jsonb,
            UNIQUE (lesson_id, position)
        )
    """))


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(sa.text("DROP TABLE sections"))
    op.execute(sa.text("DROP TABLE lessons"))
    op.execute(sa.text("DROP TABLE books"))
