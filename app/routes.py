from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session

from app import queries
from app.database import get_db
from app.schemas import BookResponse, LessonResponse, SectionResponse

router = APIRouter(prefix="/books", tags=["books"])
Database = Annotated[Session, Depends(get_db)]
PositiveId = Annotated[int, Path(gt=0)]


@router.get("", response_model=list[BookResponse])
def get_books(db: Database):
    return queries.list_books(db)


@router.get("/{book_id}/lessons/{lesson_number}", response_model=LessonResponse)
def get_lesson(book_id: PositiveId, lesson_number: PositiveId, db: Database):
    lesson = queries.find_lesson(db, book_id, lesson_number)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")

    return LessonResponse(
        id=lesson.id,
        book_id=lesson.book_id,
        lesson_number=lesson.lesson_number,
        title=lesson.title,
        content=lesson.content,
        sections=[
            SectionResponse.model_validate(section)
            for section in queries.list_sections(db, lesson.id)
        ],
    )
