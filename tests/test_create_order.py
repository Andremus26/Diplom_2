import allure
import pytest
import requests
from data import BASE_URL, ORDERS_ENDPOINT, INGREDIENTS_ENDPOINT
from data import ERR_NO_INGREDIENTS, ERR_UNAUTHORISED, INVALID_INGREDIENT_HASH

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    def test_create_order_with_auth_success(self, auth_token, ingredients_list):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": ingredients_list}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload, headers=headers)
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()
        assert "number" in response.json()["order"]

    @allure.title("Создание заказа без авторизации, но с валидными ингредиентами")
    def test_create_order_without_auth_success(self, ingredients_list):
        payload = {"ingredients": ingredients_list}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload)
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа без ингредиентов (должен вернуть 400)")
    def test_create_order_no_ingredients_fails(self, auth_token):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": []}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload, headers=headers)
        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == ERR_NO_INGREDIENTS

    @allure.title("Создание заказа с невалидным хешем ингредиента (500)")
    def test_create_order_invalid_ingredient_hash_fails(self, auth_token):
        headers = {"Authorization": auth_token}
        payload = {"ingredients": [INVALID_INGREDIENT_HASH]}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload, headers=headers)
        # По документации сервер возвращает 500 Internal Server Error
        assert response.status_code == 500

    @allure.title("Создание заказа без авторизации и без ингредиентов")
    def test_create_order_no_auth_no_ingredients_fails(self):
        payload = {"ingredients": []}
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=payload)
        assert response.status_code == 400
        assert response.json()["message"] == ERR_NO_INGREDIENTS