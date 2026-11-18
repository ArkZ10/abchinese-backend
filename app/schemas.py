from typing import Literal

from pydantic import BaseModel, ConfigDict, JsonValue


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    volume: int | None


class SectionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    type: Literal["dialogue", "vocabulary", "grammar", "activity"]
    position: int
    content: JsonValue


class LessonResponse(BaseModel):
    id: int
    book_id: int
    lesson_number: int
    title: str
    content: JsonValue
    sections: list[SectionResponse]
