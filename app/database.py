"""SQLAlchemy engine, фабрика сессий и FastAPI-зависимость."""

from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import DATABASE_URL


class Base(DeclarativeBase):
    """Общий базовый класс ORM-моделей."""


connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Iterator[Session]:
    """Выдаёт сессию на запрос и закрывает её после ответа."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
