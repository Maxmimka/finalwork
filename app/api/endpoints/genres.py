"""Маршруты справочника жанров."""

from fastapi import APIRouter, HTTPException

from app.api.dependencies import DbSession
from app.crud.catalog import get_all_genres, get_genre
from app.schemas.catalog import GenreRead

router = APIRouter(prefix="/genres", tags=["Жанры"])


@router.get("", response_model=list[GenreRead], summary="Все жанры")
def list_genres(db: DbSession):
    """Возвращает весь справочник жанров."""
    return get_all_genres(db)


@router.get("/{genre_id}", response_model=GenreRead, summary="Жанр по id")
def genre_details(genre_id: int, db: DbSession):
    """Возвращает жанр или HTTP 404."""
    genre = get_genre(db, genre_id)
    if genre is None:
        raise HTTPException(status_code=404, detail="Жанр не найден")
    return genre
