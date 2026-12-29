"""Схемы профиля и аутентификации."""

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    """Поля регистрации пользователя."""

    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    favorite_genre_id: int | None = None


class UserRead(BaseModel):
    """Публичный профиль без пароля и его хеша."""

    model_config = ConfigDict(from_attributes=True)
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    favorite_genre_id: int | None


class UserUpdate(BaseModel):
    """Необязательные изменения профиля."""

    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)
    favorite_genre_id: int | None = None


class UserChangePassword(BaseModel):
    """Старый пароль и новый пароль для смены учётных данных."""

    old_password: str
    new_password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    """Учётные данные входа."""

    email: EmailStr
    password: str


class RefreshRequest(BaseModel):
    """Тело запроса на обновление пары JWT."""

    refresh_token: str


class TokenPair(BaseModel):
    """Ответ с access и refresh токенами."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
