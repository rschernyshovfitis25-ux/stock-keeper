## feat(accounts): реєстрація бізнес-акаунта (US-001)

### Що зроблено
Реалізовано User Story **US-001** «Як власник бізнесу, я хочу зареєструвати акаунт свого бізнесу за email та паролем, щоб почати вести облік товарів у системі».
Додано каркас backend на Django + DRF, моделі `Business` і `User` (відповідно до Class Diagram з ЛР №5) та API реєстрації з видачею JWT.

### Зміни
- `src/backend/config/` – налаштування Django: PostgreSQL через змінні оточення (SQLite локально), DRF, SimpleJWT (access 24 год – NFR-003), валідатори паролів, throttling.
- `accounts/models.py` – `Business` (tenant), кастомний `User` із входом за email і роллю `Role` (OWNER / MANAGER / SELLER / ACCOUNTANT).
- `accounts/serializers.py` – валідація: нормалізація email, перевірка дубліката без урахування регістру, валідатори паролів Django.
- `accounts/services.py` – `register_business()`: атомарне створення бізнесу та власника, обробка гонки за email.
- `accounts/views.py`, `accounts/urls.py` – `POST /api/auth/register/`, `POST /api/auth/login/`, `POST /api/auth/token/refresh/`.
- `accounts/tests/test_register.py` – 8 тестів за критеріями прийняття US-001.
- `src/backend/README.md` – інструкція запуску.

### Як перевірити
```bash
cd src/backend
pip install -r requirements.txt
python manage.py migrate
python manage.py test accounts          # очікується: Ran 8 tests ... OK
python manage.py runserver
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"business_name":"Кава на розі","email":"owner@example.com","password":"S3cure-pass!"}'
```
1. Перша реєстрація → `201`, у відповіді `user.role = OWNER` і пара JWT.
2. Повтор з `Owner@Example.com` → `400` «Цей email вже зареєстровано».
3. Пароль `password` → `400` «Пароль надто відомий.»

### Поза межами PR
- Лист підтвердження email (FR-002, Should Have) – окремий Issue.

Closes #1
