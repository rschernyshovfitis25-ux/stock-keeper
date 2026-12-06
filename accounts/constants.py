"""Спільні константи та допоміжні функції модуля облікових записів."""

BUSINESS_NAME_MAX_LENGTH = 200
FULL_NAME_MAX_LENGTH = 150

EMAIL_ALREADY_REGISTERED = "Цей email вже зареєстровано"


def normalize_email(email: str) -> str:
    """Єдине правило нормалізації email: без пробілів по краях, у нижньому регістрі."""
    return email.strip().lower()
