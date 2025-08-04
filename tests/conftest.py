import pytest
import requests
import sys
import os

from tests.utils.data_generator import DataGenerator

# Добавляем путь к tests в sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from api.api_manager import ApiManager


@pytest.fixture(scope="session")
def session():
    """
    Фикстура для создания HTTP-сессии.
    """
    http_session = requests.Session()
    yield http_session
    http_session.close()

@pytest.fixture(scope="session")
def api_manager(session):
    """
    Фикстура для создания экземпляра ApiManager.
    """
    return ApiManager(session)


@pytest.fixture
def test_user():
    """
    Фикстура для создания тестового пользователя.
    """
    data_generator = DataGenerator()  
    random_email = data_generator.generate_random_email()
    random_name = data_generator.generate_random_name()
    random_password = data_generator.generate_random_password()

    return {
        "email": random_email,
        "fullName": random_name,
        "password": random_password,
        "passwordRepeat": random_password,
        "roles": ["USER"]
    }

@pytest.fixture  
def admin_user_login(test_user):
    
    admin_data = test_user.copy()
    admin_data["roles"] = ["ADMIN"]
    return admin_data    

@pytest.fixture
def registered_user(api_manager, test_user):
    """
    Фикстура для создания зарегистрированного пользователя.
    """
    response = api_manager.auth_api.register_user(test_user)
    return test_user


@pytest.fixture(scope="class")
def authorized_admin(api_manager):
    """
    Фикстура для создания авторизованного ApiManager.
    """
    # Авторизуемся под админом
    login_data = {
        "email": "api1@gmail.com",
        "password": "asdqwe123Q"
    }

    auth_response = api_manager.auth_api.login_user(login_data)
    assert auth_response.status_code == 201, f"Ошибка авторизации: {auth_response.text}"
    auth_data = auth_response.json()
    assert "accessToken" in auth_data, f"Токен не пришёл: {auth_data}"

    api_manager.session.headers.update({
        "Authorization": f"Bearer {auth_data['accessToken']}"
    })
    return api_manager

@pytest.fixture(scope="function")
def create_movie_data():

    return {
              "name": "Название фильма",
              "imageUrl": "https://example.com/image.png",
              "price": 100,
              "description": "Описание фильма",
              "location": "SPB",
              "published": True,
              "genreId": 1
            }