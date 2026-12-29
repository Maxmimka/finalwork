"""Модель жанра фильма."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Genre(Base):
    """Жанр, связанный с несколькими фильмами и пользователями."""

    __tablename__ = "genres"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    movies: Mapped[list["Movie"]] = relationship(back_populates="genre")
    users: Mapped[list["User"]] = relationship(back_populates="favorite_genre")
