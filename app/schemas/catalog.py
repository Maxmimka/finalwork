"""Схемы жанров, режиссёров и фильмов."""

from pydantic import BaseModel, ConfigDict, Field


class GenreRead(BaseModel):
    """Жанр для ответа API."""

    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class GenreCreate(BaseModel):
    """Данные для создания жанра."""

    name: str = Field(min_length=1, max_length=80)


class DirectorRead(BaseModel):
    """Режиссёр для ответа API."""

    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class DirectorCreate(BaseModel):
    """Данные для создания режиссёра."""

    name: str = Field(min_length=1, max_length=120)


class MovieRead(BaseModel):
    """Данные фильма для ответа API."""

    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: str
    trailer: str
    year: int
    rating: float
    genre_id: int
    director_id: int


class MovieCreate(BaseModel):
    """Данные для создания фильма."""

    title: str = Field(min_length=1, max_length=200)
    description: str = ""
    trailer: str = ""
    year: int = Field(ge=1888, le=2100)
    rating: float = Field(ge=0, le=10)
    genre_id: int
    director_id: int
