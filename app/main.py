"""Точка входа REST API библиотеки фильмов."""

from fastapi import FastAPI

from app.api.endpoints import auth, directors, favorites, genres, movies, users
from app.database import Base, engine
from app import models

app = FastAPI(title="Фильмотека API", version="1.0.0",
              description="Каталог фильмов, профили, JWT-аутентификация и избранное.")
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(movies.router)
app.include_router(genres.router)
app.include_router(directors.router)
app.include_router(favorites.router)
Base.metadata.create_all(bind=engine)


@app.get("/", tags=["Служебное"], summary="Информация об API")
def root():
    """Показывает ссылку на автоматически созданную документацию."""
    return {"service": "Фильмотека API", "docs": "/docs"}
