"""DAO для пользователей и избранного."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Favorite, Movie, User
from app.services.auth import hash_password, verify_password


def get_user_by_email(db: Session, email: str) -> User | None:
    """Ищет пользователя по email."""
    return db.scalar(select(User).where(User.email == email.lower()))


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """Ищет пользователя по первичному ключу."""
    return db.get(User, user_id)


def create_user(db: Session, *, email: str, password: str, first_name: str,
                last_name: str, favorite_genre_id: int | None) -> User:
    """Хеширует пароль и создаёт пользователя."""
    user = User(email=email.lower(), hashed_password=hash_password(password),
                first_name=first_name, last_name=last_name,
                favorite_genre_id=favorite_genre_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user: User, fields: dict) -> User:
    """Обновляет только переданные поля профиля."""
    for key, value in fields.items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user


def change_password(db: Session, user: User, new_password: str) -> None:
    """Сохраняет хеш нового пароля."""
    user.hashed_password = hash_password(new_password)
    db.commit()


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Возвращает пользователя только при правильном пароле."""
    user = get_user_by_email(db, email)
    if user is None or not verify_password(password, user.hashed_password):
        return None
    return user


def add_favorite(db: Session, user_id: int, movie_id: int) -> None:
    """Добавляет пару избранного, не создавая дубликат."""
    if db.get(Favorite, (user_id, movie_id)) is None:
        db.add(Favorite(user_id=user_id, movie_id=movie_id))
        db.commit()


def remove_favorite(db: Session, user_id: int, movie_id: int) -> bool:
    """Удаляет пару избранного; сообщает, была ли она найдена."""
    favorite = db.get(Favorite, (user_id, movie_id))
    if favorite is None:
        return False
    db.delete(favorite)
    db.commit()
    return True


def get_favorites(db: Session, user_id: int) -> list:
    """Возвращает фильмы из списка избранного пользователя."""
    query = select(Movie).join(Favorite, Favorite.movie_id == Movie.id)
    return list(db.scalars(query.where(Favorite.user_id == user_id)))
