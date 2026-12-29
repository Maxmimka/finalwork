"""Маршруты профиля и избранного текущего пользователя."""

from fastapi import APIRouter, HTTPException

from app.api.dependencies import CurrentUser, DbSession
from app.crud.catalog import get_genre
from app.crud.user import change_password, get_favorites, update_user
from app.schemas.catalog import MovieRead
from app.schemas.user import UserChangePassword, UserRead, UserUpdate
from app.services.auth import verify_password

router = APIRouter(prefix="/users/me", tags=["Пользователи"])


@router.get("", response_model=UserRead, summary="Профиль пользователя")
def read_profile(user: CurrentUser):
    """Возвращает профиль без хеша пароля."""
    return user


@router.patch("", response_model=UserRead, summary="Изменить профиль")
def edit_profile(payload: UserUpdate, user: CurrentUser, db: DbSession):
    """Обновляет имя, фамилию и/или любимый жанр."""
    fields = payload.model_dump(exclude_unset=True)
    genre_id = fields.get("favorite_genre_id")
    if genre_id is not None and get_genre(db, genre_id) is None:
        raise HTTPException(status_code=404, detail="Жанр не найден")
    return update_user(db, user, fields)


@router.put("/password", status_code=204, summary="Сменить пароль")
def edit_password(payload: UserChangePassword, user: CurrentUser, db: DbSession):
    """Проверяет старый пароль и сохраняет хеш нового."""
    if not verify_password(payload.old_password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Старый пароль указан неверно")
    change_password(db, user, payload.new_password)


@router.get("/favorites", response_model=list[MovieRead], summary="Избранные фильмы")
def favorites(user: CurrentUser, db: DbSession):
    """Возвращает фильмы из избранного текущего пользователя."""
    return get_favorites(db, user.id)
