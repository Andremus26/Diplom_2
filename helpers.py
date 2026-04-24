import random
import string

def generate_random_string(length=10):
    """Генерирует случайную строку из букв и цифр."""
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

def generate_random_email():
    """Генерирует случайный email."""
    return f"{generate_random_string(8)}@test.ru"

def generate_random_user_data():
    """Генерирует данные для регистрации случайного пользователя."""
    return {
        "email": generate_random_email(),
        "password": generate_random_string(6),
        "name": generate_random_string(6)
    }