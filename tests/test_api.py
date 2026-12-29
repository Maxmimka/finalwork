"""Базовые сценарии регистрации, доступа и каталога."""


def test_registration_login_and_protected_profile(client):
    """Профиль закрыт без токена и доступен после регистрации/входа."""
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200
    assert client.get("/users/me").status_code == 401
    response = client.post("/auth/register", json={
        "email": "reader@example.com", "password": "long-password",
        "first_name": "Иван", "last_name": "Читатель",
    })
    assert response.status_code == 201
    tokens = response.json()
    login = client.post("/auth/login", json={
        "email": "reader@example.com", "password": "long-password",
    })
    assert login.status_code == 200
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}
    profile = client.get("/users/me", headers=headers)
    assert profile.status_code == 200
    assert profile.json()["email"] == "reader@example.com"
    assert "hashed_password" not in profile.json()
    edited = client.patch("/users/me", headers=headers,
                          json={"first_name": "Обновлено"})
    assert edited.status_code == 200 and edited.json()["first_name"] == "Обновлено"
    changed = client.put("/users/me/password", headers=headers,
                         json={"old_password": "long-password",
                               "new_password": "another-password"})
    assert changed.status_code == 204
    assert client.post("/auth/login", json={
        "email": "reader@example.com", "password": "long-password",
    }).status_code == 401
    assert client.post("/auth/login", json={
        "email": "reader@example.com", "password": "another-password",
    }).status_code == 200


def test_catalog_and_favorites(client, db_session):
    """Справочники, фильм, пагинация и избранное связаны корректно."""
    from app.models import Director, Genre, Movie

    genre = Genre(name="Тест")
    director = Director(name="Режиссёр теста")
    db_session.add_all([genre, director])
    db_session.flush()
    movies = [Movie(title=f"Фильм теста {index}", description="Описание", trailer="",
                    year=2000 + index, rating=8.5, genre_id=genre.id,
                    director_id=director.id) for index in range(14)]
    db_session.add_all(movies)
    db_session.commit()
    movie = movies[0]
    assert client.get("/genres").json()[0]["name"] == "Тест"
    assert client.get("/directors/1").status_code == 200
    first_page = client.get("/movies?page=1").json()
    second_page = client.get("/movies?page=2").json()
    assert len(first_page) == 12 and len(second_page) == 2
    newest = client.get("/movies?status=new").json()
    assert newest[0]["title"] == "Фильм теста 13"
    assert client.get(f"/movies/{movie.id}").status_code == 200

    tokens = client.post("/auth/register", json={
        "email": "fan@example.com", "password": "long-password",
        "first_name": "Кино", "last_name": "Фанат",
    }).json()
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}
    assert client.post(f"/favorites/movies/{movie.id}", headers=headers).status_code == 204
    assert client.get("/users/me/favorites", headers=headers).json()[0]["id"] == movie.id
    assert client.delete(f"/favorites/movies/{movie.id}", headers=headers).status_code == 204


def test_refresh_token(client):
    """Refresh token имеет отдельное назначение и обновляет пару JWT."""
    tokens = client.post("/auth/register", json={
        "email": "refresh@example.com", "password": "long-password",
        "first_name": "А", "last_name": "Б",
    }).json()
    response = client.put("/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert response.status_code == 200
    assert response.json()["access_token"]
