import pytest
import requests

from tests.api.api_manager import ApiManager
from tests.conftest import create_movie_data


class TestMovieAPI:

    def test_get_movies(self, authorized_admin):

        response = authorized_admin.movies_api.get_movies()
        response_data = response.json()

        assert "movies" in response_data, "Список фильмов отсутствует в ответе"
        assert "movies", "Список movies пустой"
        assert isinstance(response_data["movies"], list), "Фильмы должны быть списком"

    def test_create_movie(self, authorized_admin, create_movie_data):

        response = authorized_admin.movies_api.create_movie(create_movie_data)
        response_data = response.json()

        # Проверки
        assert "id" in response_data, "ID фильма отсутствует в ответе"
        assert response_data["name"] == create_movie_data["name"], "Название фильма не совпадает"
        assert response_data["description"] == create_movie_data["description"], "Описание фильма не совпадает"
        assert response_data["price"] == create_movie_data["price"], "Цена фильма не совпадает"
        assert response_data["location"] == create_movie_data["location"], "Локация фильма не совпадает"

        # Очистка - удаляем созданный фильм
        movie_id = response_data["id"]
        authorized_admin.movies_api.delete_movie(movie_id)

    def test_get_movie_by_id_success(self, api_manager: ApiManager):

        # Сначала получаем список фильмов, чтобы найти существующий ID
        movies_response = api_manager.movies_api.get_movies()
        movies_data = movies_response.json()

        # Проверяем, что есть фильмы в списке
        assert "movies" in movies_data, "Список фильмов отсутствует в ответе"
        assert len(movies_data["movies"]) > 0, "Список фильмов пуст"

        # Берем ID первого фильма из списка
        movie_id = movies_data["movies"][0]["id"]

        # Получаем фильм по ID
        response = api_manager.movies_api.get_movie_by_id(movie_id)
        response_data = response.json()

        # Проверки
        assert response_data["id"] == movie_id, "ID фильма не совпадает"
        assert "name" in response_data, "Название фильма отсутствует"
        assert "description" in response_data, "Описание фильма отсутствует"
        assert "price" in response_data, "Цена фильма отсутствует"
        assert "location" in response_data, "Локация фильма отсутствует"




