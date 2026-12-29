"""Модель пользователя библиотеки."""

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class User(Base):
    """Учётная запись с хешем пароля, жанром и избранными фильмами."""

    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(100))
    favorite_genre_id: Mapped[int | None] = mapped_column(ForeignKey("genres.id"), nullable=True)
    favorite_genre: Mapped["Genre | None"] = relationship(back_populates="users")
    favorites: Mapped[list["Favorite"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )
