"""Импорт моделей для регистрации метаданных SQLAlchemy."""

from app.models.director import Director
from app.models.favorite import Favorite
from app.models.genre import Genre
from app.models.movie import Movie
from app.models.user import User

__all__ = ["Director", "Favorite", "Genre", "Movie", "User"]
