"""Публичные маршруты каталога фильмов."""

from fastapi import APIRouter, HTTPException, Query

from app.api.dependencies import DbSession
from app.crud.catalog import get_movie, get_movies
from app.schemas.catalog import MovieRead

router = APIRouter(prefix="/movies", tags=["Фильмы"])


@router.get("", response_model=list[MovieRead], summary="Список фильмов")
def list_movies(db: DbSession, page: int | None = Query(default=None, ge=1),
                status: str | None = Query(default=None, description="new — новинки сначала")):
    """Возвращает фильмы; при page выдаёт 12 записей на страницу."""
    return get_movies(db, page=page, status=status)


@router.get("/{movie_id}", response_model=MovieRead, summary="Карточка фильма")
def movie_details(movie_id: int, db: DbSession):
    """Возвращает фильм по id или HTTP 404."""
    movie = get_movie(db, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    return movie
