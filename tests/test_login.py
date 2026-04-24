import allure
import requests
from data import BASE_URL, LOGIN_ENDPOINT, ERR_INVALID_CREDENTIALS

@allure.feature("Авторизация пользователя")
class TestLogin:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user_success(self, create_and_delete_user):
        user_data, _ = create_and_delete_user
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_data)
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Вход с неверным логином")
    def test_login_invalid_email_fails(self, create_and_delete_user):
        user_data, _ = create_and_delete_user
        login_data = {
            "email": "wrong@test.ru",
            "password": user_data["password"]
        }
        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_data)
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == ERR_INVALID_CREDENTIALS

    @allure.title("Вход с неверным паролем")
    def test_login_invalid_password_fails(self, create_and_delete_user):
        user_data, _ = create_and_delete_user
        login_data = {
            "email": user_data["email"],
            "password": "wrongpassword"
        }
        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_data)
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == ERR_INVALID_CREDENTIALS

    @allure.title("Вход без пароля")
    def test_login_missing_password_fails(self, create_and_delete_user):
        user_data, _ = create_and_delete_user
        login_data = {
            "email": user_data["email"]
        }
        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=login_data)
        assert response.status_code == 401
        assert response.json()["message"] == ERR_INVALID_CREDENTIALS