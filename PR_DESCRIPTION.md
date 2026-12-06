## refactor: покращення якості коду модуля реєстрації (ЛР №7)

### Що зроблено
Рефакторинг коду US-001 за результатами ручного аналізу метрик і ШІ-аналізу. Зовнішня поведінка API не змінилась – усі 8 тестів проходять без змін.

### Зміни
- **DRY:** нормалізацію email винесено в `normalize_email()`, повідомлення про зайнятий email – у константу `EMAIL_ALREADY_REGISTERED` (`accounts/constants.py`).
- **SRP:** `register_business()` тільки створює бізнес і власника; токени видає view, а відповідь формує `RegistrationResultSerializer`.
- **Magic numbers / naming:** `max_length` 200/150 замінено константами; імпорт `validate_password` перейменовано на `django_validate_password`, щоб його не перекривав метод серіалізатора.
- **settings.py:** функції `env()`, `env_bool()`, `env_list()`, `secret_key()`, `database_config()` з early return замість розгалужень на рівні модуля.

### Метрики до / після
| Метрика | До | Після |
|---|---|---|
| Дубльовані фрагменти (нормалізація email, текст помилки, max_length) | 4 | 0 |
| Відповідальностей у `register_business()` | 3 | 2 |
| Рядків у `RegisterView.post` | 15 | 9 |
| SLOC `views.py` | 26 | 21 |
| Звернень до `os.environ` у settings.py | 10 | 1 |
| Розгалужень на рівні модуля settings.py (CC модуля) | 4 | 1 |
| Максимальна CC функції/методу (radon) | 2 | 3 (`env_list`, `secret_key`) |
| Проблеми зі зведеного списку аналізу | 7 | 1 (DIP для токенів свідомо залишено) |
| flake8 | 0 зауважень | 0 зауважень |

### Як перевірити
```bash
cd src/backend
python manage.py test accounts      # Ran 8 tests ... OK
pip install radon && radon cc -s accounts config
```
