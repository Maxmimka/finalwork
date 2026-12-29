"""Хеширование паролей и работа с JWT."""

from datetime import datetime, timedelta, timezone

import jwt
from passlib.context import CryptContext

from app.core.config import (ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM,
                             REFRESH_TOKEN_EXPIRE_DAYS, SECRET_KEY)

password_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def hash_password(password: str) -> str:
    """Создаёт стойкий хеш пароля."""
    return password_context.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """Сравнивает открытый пароль с сохранённым хешем."""
    return password_context.verify(password, hashed_password)


def _create_token(user_id: int, token_type: str, expires: timedelta) -> str:
    """Создаёт подписанный JWT с типом и сроком действия."""
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": str(user_id), "type": token_type,
                       "iat": now, "exp": now + expires}, SECRET_KEY, algorithm=ALGORITHM)


def create_access_token(user_id: int) -> str:
    """Создаёт короткоживущий access token."""
    return _create_token(user_id, "access", timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))


def create_refresh_token(user_id: int) -> str:
    """Создаёт refresh token с более длинным сроком действия."""
    return _create_token(user_id, "refresh", timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))


def decode_token(token: str, expected_type: str = "access") -> int | None:
    """Проверяет подпись, срок и назначение токена; возвращает user id."""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != expected_type:
            return None
        return int(payload["sub"])
    except (jwt.PyJWTError, KeyError, TypeError, ValueError):
        return None
