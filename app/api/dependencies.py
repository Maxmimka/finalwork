"""Зависимость, извлекающая пользователя из access JWT."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.crud.user import get_user_by_id
from app.database import get_db
from app.models import User
from app.services.auth import decode_token

bearer_scheme = HTTPBearer()


def get_current_user(credentials: Annotated[HTTPAuthorizationCredentials,
                                             Depends(bearer_scheme)],
                     db: Annotated[Session, Depends(get_db)]) -> User:
    """Проверяет access token и загружает его владельца."""
    user_id = decode_token(credentials.credentials, "access")
    user = get_user_by_id(db, user_id) if user_id is not None else None
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Недействительный токен",
                            headers={"WWW-Authenticate": "Bearer"})
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
DbSession = Annotated[Session, Depends(get_db)]
