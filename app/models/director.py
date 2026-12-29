"""Модель режиссёра."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Director(Base):
    """Режиссёр со списком снятых фильмов."""

    __tablename__ = "directors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    movies: Mapped[list["Movie"]] = relationship(back_populates="director")
