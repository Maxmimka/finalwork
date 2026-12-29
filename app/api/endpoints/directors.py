"""Маршруты справочника режиссёров."""

from fastapi import APIRouter, HTTPException

from app.api.dependencies import DbSession
from app.crud.catalog import get_all_directors, get_director
from app.schemas.catalog import DirectorRead

router = APIRouter(prefix="/directors", tags=["Режиссёры"])


@router.get("", response_model=list[DirectorRead], summary="Все режиссёры")
def list_directors(db: DbSession):
    """Возвращает весь справочник режиссёров."""
    return get_all_directors(db)


@router.get("/{director_id}", response_model=DirectorRead, summary="Режиссёр по id")
def director_details(director_id: int, db: DbSession):
    """Возвращает режиссёра или HTTP 404."""
    director = get_director(db, director_id)
    if director is None:
        raise HTTPException(status_code=404, detail="Режиссёр не найден")
    return director
