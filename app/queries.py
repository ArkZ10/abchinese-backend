from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Book, Lesson, Section


def list_books(db: Session) -> list[Book]:
    return list(db.scalars(select(Book).order_by(Book.id)))


def find_lesson(db: Session, book_id: int, lesson_number: int) -> Lesson | None:
    return db.scalar(
        select(Lesson).where(
            Lesson.book_id == book_id,
            Lesson.lesson_number == lesson_number,
        )
    )


def list_sections(db: Session, lesson_id: int) -> list[Section]:
    return list(db.scalars(
        select(Section).where(Section.lesson_id == lesson_id).order_by(Section.position)
    ))
