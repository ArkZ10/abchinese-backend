from sqlalchemy import BigInteger, CheckConstraint, Identity, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Book(Base):
    __tablename__ = "books"
    __table_args__ = (CheckConstraint("volume > 0"),)

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    title: Mapped[str] = mapped_column(Text)
    volume: Mapped[int | None] = mapped_column(Integer)
