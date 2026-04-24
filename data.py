BASE_URL = "https://stellarburgers.education-services.ru/api"

# Эндпоинты
REGISTER_ENDPOINT = "/auth/register"
LOGIN_ENDPOINT = "/auth/login"
ORDERS_ENDPOINT = "/orders"
INGREDIENTS_ENDPOINT = "/ingredients"

# Сообщения об ошибках
ERR_USER_EXISTS = "User already exists"
ERR_REQUIRED_FIELDS = "Email, password and name are required fields"
ERR_INVALID_CREDENTIALS = "email or password are incorrect"
ERR_NO_INGREDIENTS = "Ingredient ids must be provided"
ERR_UNAUTHORISED = "You should be authorised"

# Валидные хеши ингредиентов (берём из ответа GET /ingredients)
VALID_INGREDIENTS = [
    "60d3b41abdacab0026a733c6",  # Краторная булка N-200i
    "60d3b41abdacab0026a733c7",  # Флюоресцентная булка R2-D3
    "60d3b41abdacab0026a733c8",  # Мясо бессмертных моллюсков Protostomia
    "60d3b41abdacab0026a733c9",  # Говяжий метеорит (отбивная)
    "60d3b41abdacab0026a733ca",  # Соус Spicy-X
    "60d3b41abdacab0026a733cb",  # Соус традиционный галактический
    "60d3b41abdacab0026a733cc",  # Сыр с астероидной плесенью
    "60d3b41abdacab0026a733cd",  # Мини-салат Экзо-Плантаго
    "60d3b41abdacab0026a733ce",  # Бессмертные моллюски Protostomia
    "60d3b41abdacab0026a733cf",  # Хрустящие минеральные кольца
    "60d3b41abdacab0026a733d0"   # Плоды Фалленианского дерева
]

# Невалидный хеш ингредиента
INVALID_INGREDIENT_HASH = "invalid_hash_12345"