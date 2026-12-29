"""Добавляет демонстрационные жанры, режиссёров и фильмы в пустую БД."""

from sqlalchemy import select

from app.database import Base, SessionLocal, engine
from app import models
from app.models import Director, Genre, Movie


def seed() -> None:
    """Создаёт небольшой каталог, если в базе ещё нет фильмов."""
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        if db.scalar(select(Movie.id).limit(1)) is not None:
            print("В базе уже есть фильмы; начальные данные не добавлены.")
            return
        drama = Genre(name="Драма")
        sci_fi = Genre(name="Фантастика")
        director_a = Director(name="Кристофер Нолан")
        director_b = Director(name="Хаяо Миядзаки")
        db.add_all([drama, sci_fi, director_a, director_b])
        db.flush()
        db.add_all([
            Movie(title="Начало", description="История о снах внутри снов.",
                  trailer="https://example.com/inception", year=2010, rating=8.8,
                  genre_id=sci_fi.id, director_id=director_a.id),
            Movie(title="Интерстеллар", description="Путешествие через космос.",
                  trailer="https://example.com/interstellar", year=2014, rating=8.7,
                  genre_id=sci_fi.id, director_id=director_a.id),
            Movie(title="Унесённые призраками", description="Приключение Тихиро.",
                  trailer="https://example.com/spirited-away", year=2001, rating=8.6,
                  genre_id=drama.id, director_id=director_b.id),
        ])
        db.commit()
        print("Добавлены демонстрационные жанры, режиссёры и фильмы.")


if __name__ == "__main__":
    seed()
