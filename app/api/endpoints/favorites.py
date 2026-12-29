"""Защищённые маршруты управления избранным."""

from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import CurrentUser, DbSession
from app.crud.catalog import get_movie
from app.crud.user import add_favorite, remove_favorite

router = APIRouter(prefix="/favorites/movies", tags=["Избранное"])


@router.post("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT,
             summary="Добавить фильм в избранное")
def add_movie(movie_id: int, user: CurrentUser, db: DbSession):
    """Добавляет существующий фильм в список пользователя."""
    if get_movie(db, movie_id) is None:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    add_favorite(db, user.id, movie_id)


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT,
               summary="Убрать фильм из избранного")
def delete_movie(movie_id: int, user: CurrentUser, db: DbSession):
    """Удаляет фильм из списка или возвращает HTTP 404."""
    if not remove_favorite(db, user.id, movie_id):
        raise HTTPException(status_code=404, detail="Фильм не найден в избранном")
