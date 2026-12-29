"""Регистрация, вход и обновление JWT."""

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.api.dependencies import DbSession
from app.crud.user import authenticate_user, create_user, get_user_by_email
from app.models import Genre
from app.schemas.user import LoginRequest, RefreshRequest, TokenPair, UserCreate
from app.services.auth import create_access_token, create_refresh_token, decode_token

router = APIRouter(prefix="/auth", tags=["Аутентификация"])


def issue_tokens(user_id: int) -> TokenPair:
    """Выпускает пару access/refresh для пользователя."""
    return TokenPair(access_token=create_access_token(user_id),
                     refresh_token=create_refresh_token(user_id))


@router.post("/register", response_model=TokenPair, status_code=status.HTTP_201_CREATED,
             summary="Регистрация пользователя")
def register(payload: UserCreate, db: DbSession):
    """Создаёт учётную запись с хешированным паролем и выдаёт токены."""
    if get_user_by_email(db, str(payload.email)):
        raise HTTPException(status_code=409, detail="Email уже зарегистрирован")
    if payload.favorite_genre_id is not None and db.get(Genre, payload.favorite_genre_id) is None:
        raise HTTPException(status_code=404, detail="Жанр не найден")
    try:
        user = create_user(db, email=str(payload.email), password=payload.password,
                           first_name=payload.first_name, last_name=payload.last_name,
                           favorite_genre_id=payload.favorite_genre_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email уже зарегистрирован") from exc
    return issue_tokens(user.id)


@router.post("/login", response_model=TokenPair, summary="Вход в систему")
def login(payload: LoginRequest, db: DbSession):
    """Проверяет email и пароль, затем выдаёт пару JWT."""
    user = authenticate_user(db, str(payload.email), payload.password)
    if user is None:
        raise HTTPException(status_code=401, detail="Неверный email или пароль",
                            headers={"WWW-Authenticate": "Bearer"})
    return issue_tokens(user.id)


@router.put("/refresh", response_model=TokenPair, summary="Обновить токены")
def refresh(payload: RefreshRequest, db: DbSession):
    """Проверяет refresh token и выпускает новую пару токенов."""
    user_id = decode_token(payload.refresh_token, "refresh")
    if user_id is None:
        raise HTTPException(status_code=401, detail="Недействительный refresh token")
    from app.crud.user import get_user_by_id
    if get_user_by_id(db, user_id) is None:
        raise HTTPException(status_code=401, detail="Пользователь не найден")
    return issue_tokens(user_id)
