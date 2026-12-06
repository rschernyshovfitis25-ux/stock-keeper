# StockKeeper backend (Django + DRF)

## Запуск локально

```bash
cd src/backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Без змінних `DATABASE_*` використовується SQLite; для PostgreSQL задайте
`DATABASE_NAME`, `DATABASE_USER`, `DATABASE_PASSWORD`, `DATABASE_HOST`, `DATABASE_PORT`.
У продакшені обов'язкові `DJANGO_DEBUG=0` і `DJANGO_SECRET_KEY`.

## Тести

```bash
python manage.py test accounts
```

## API автентифікації (US-001)

| Метод | URL | Опис |
|---|---|---|
| POST | `/api/auth/register/` | Реєстрація бізнесу та власника → 201 + JWT |
| POST | `/api/auth/login/` | Вхід за email і паролем → JWT |
| POST | `/api/auth/token/refresh/` | Оновлення access-токена |
