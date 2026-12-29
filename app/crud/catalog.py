"""DAO для фильмов, жанров и режиссёров."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Director, Genre, Movie


def get_movie(db: Session, movie_id: int) -> Movie | None:
    """Возвращает фильм по идентификатору."""
    return db.get(Movie, movie_id)


def get_movies(db: Session, page: int | None = None, status: str | None = None) -> list[Movie]:
    """Список фильмов; page задаёт 12 записей, new сортирует по году."""
    query = select(Movie)
    if status == "new":
        query = query.order_by(Movie.year.desc(), Movie.id.desc())
    else:
        query = query.order_by(Movie.id)
    if page is not None:
        query = query.offset((page - 1) * 12).limit(12)
    return list(db.scalars(query))


def get_genre(db: Session, genre_id: int) -> Genre | None:
    """Возвращает жанр по идентификатору."""
    return db.get(Genre, genre_id)


def get_all_genres(db: Session) -> list[Genre]:
    """Возвращает жанры по названию."""
    return list(db.scalars(select(Genre).order_by(Genre.name)))


def get_director(db: Session, director_id: int) -> Director | None:
    """Возвращает режиссёра по идентификатору."""
    return db.get(Director, director_id)


def get_all_directors(db: Session) -> list[Director]:
    """Возвращает режиссёров по имени."""
    return list(db.scalars(select(Director).order_by(Director.name)))
