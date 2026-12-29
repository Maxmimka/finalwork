"""Модель фильма."""

from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Movie(Base):
    """Фильм, относящийся к жанру и режиссёру."""

    __tablename__ = "movies"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), index=True)
    description: Mapped[str] = mapped_column(Text, default="")
    trailer: Mapped[str] = mapped_column(String(500), default="")
    year: Mapped[int] = mapped_column(Integer, index=True)
    rating: Mapped[float] = mapped_column(Float, default=0.0)
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.id"))
    director_id: Mapped[int] = mapped_column(ForeignKey("directors.id"))
    genre: Mapped["Genre"] = relationship(back_populates="movies")
    director: Mapped["Director"] = relationship(back_populates="movies")
    favorites: Mapped[list["Favorite"]] = relationship(
        back_populates="movie", cascade="all, delete-orphan"
    )
