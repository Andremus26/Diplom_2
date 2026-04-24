import pytest
import requests
from data import BASE_URL, REGISTER_ENDPOINT, LOGIN_ENDPOINT, ORDERS_ENDPOINT
from helpers import generate_random_user_data

@pytest.fixture
def create_and_delete_user():
    """Создаёт пользователя, возвращает его данные и токены, после теста удаляет."""
    user_data = generate_random_user_data()
    response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
    assert response.status_code == 200, "Не удалось создать пользователя в фикстуре"
    token = response.json().get("accessToken")
    yield user_data, token
    # Удаление пользователя (эндпоинт DELETE /api/auth/user требует токен)
    if token:
        headers = {"Authorization": token}
        requests.delete(f"{BASE_URL}/auth/user", headers=headers)

@pytest.fixture
def auth_token(create_and_delete_user):
    """Возвращает только токен авторизации."""
    _, token = create_and_delete_user
    return token

@pytest.fixture
def ingredients_list():
    """Возвращает список валидных хешей ингредиентов (первые два для заказа)."""
    from data import VALID_INGREDIENTS
    return [VALID_INGREDIENTS[0], VALID_INGREDIENTS[1]]