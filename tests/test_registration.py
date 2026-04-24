import allure
import pytest
import requests
from data import BASE_URL, REGISTER_ENDPOINT, ERR_USER_EXISTS, ERR_REQUIRED_FIELDS
from helpers import generate_random_user_data

@allure.feature("Регистрация пользователя")
class TestRegistration:

    @allure.title("Успешная регистрация уникального пользователя")
    def test_register_new_user_success(self):
        user_data = generate_random_user_data()
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Регистрация уже существующего пользователя")
    def test_register_existing_user_fails(self, create_and_delete_user):
        user_data, _ = create_and_delete_user
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == ERR_USER_EXISTS

    @allure.title("Регистрация без обязательного поля (email)")
    def test_register_missing_email_fails(self):
        user_data = generate_random_user_data()
        del user_data["email"]
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
        assert response.status_code == 403
        assert response.json()["message"] == ERR_REQUIRED_FIELDS

    @allure.title("Регистрация без обязательного поля (password)")
    def test_register_missing_password_fails(self):
        user_data = generate_random_user_data()
        del user_data["password"]
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
        assert response.status_code == 403
        assert response.json()["message"] == ERR_REQUIRED_FIELDS

    @allure.title("Регистрация без обязательного поля (name)")
    def test_register_missing_name_fails(self):
        user_data = generate_random_user_data()
        del user_data["name"]
        response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
        assert response.status_code == 403
        assert response.json()["message"] == ERR_REQUIRED_FIELDS