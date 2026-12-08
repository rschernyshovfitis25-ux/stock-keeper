# Project Portfolio: StockKeeper

**StockKeeper** – хмарна система обліку товарних запасів для малого бізнесу: каталог товарів, прихід і списання
скануванням штрихкоду, контроль залишків у реальному часі та сповіщення в Telegram про критичний залишок.

Навчальний наскрізний проєкт з дисципліни «Основи бізнес-аналізу та проджект-менеджменту в ІТ», ЧДТУ, 2026.

## Команда

| Учасник | Роль |
|---------|------|
| Чернишов Роман Святославович (група ПЗск-2404) | Project Lead, Business Analyst, Full-stack Developer, QA |

## Репозиторій

- GitHub: https://github.com/USERNAME/stock-keeper
- CI Status: [![CI](https://github.com/USERNAME/stock-keeper/actions/workflows/ci.yml/badge.svg)](https://github.com/USERNAME/stock-keeper/actions/workflows/ci.yml)

## Артефакти за лабораторними роботами

| ЛР | Тема | Документи / Артефакти | Посилання |
|----|------|-----------------------|-----------|
| ЛР1 | Ідея та середовище | Бриф, Проєктне бачення, Специфікація v0.1, Склад команди | [docs/](./) – `01_Project_Brief.docx`, `02_Vision_Document.docx`, `03_Specification_v0.1.docx`, `04_Team.docx` |
| ЛР2 | Вимоги (SRS) | SRS (20 FR, 9 NFR), 12 User Stories з Given/When/Then, GitHub Issues | [SRS.docx](SRS.docx), [issues/](../issues/), вкладка Issues |
| ЛР3 | Планування (Agile) | MoSCoW, Story Points, 4 спринти, Kanban, діаграма Ганта, ризики | [project_plan.docx](project_plan.docx), [gantt.png](gantt.png), вкладка Projects |
| ЛР4 | BPMN | Процес «Поповнення товарного запасу» (BPMN 2.0) | [diagrams/stock_replenishment.bpmn](diagrams/stock_replenishment.bpmn), [.png](diagrams/stock_replenishment.png) |
| ЛР5 | Архітектура (UML) | Use Case, Class, Sequence (PlantUML) | [diagrams/use_case.puml](diagrams/use_case.puml), [class.puml](diagrams/class.puml), [sequence_receipt.puml](diagrams/sequence_receipt.puml) |
| ЛР6 | Розробка (Git) | US-001 «Реєстрація бізнесу»: feature-гілка, 10 комітів, PR, ШІ code review | [src/backend/](../src/backend/), вкладка Pull requests |
| ЛР7 | Метрики та рефакторинг | CC, code smells, SOLID/DRY, 4 рефакторинги (дублювання 4 → 0) | PR `refactor/improve-code-quality` |
| ЛР8 | Тестування | Тест-план (14 TC), 33 тести, покриття 95 %, мутаційна перевірка | [test_plan.docx](test_plan.docx), [src/backend/tests/](../src/backend/tests/) |
| ЛР9 | CI/CD | GitHub Actions workflow, status badge, Project Portfolio | [.github/workflows/ci.yml](../.github/workflows/ci.yml) |

## Ключові рішення проєкту

- **Стек:** Python 3.12 + Django 5 / Django REST Framework (backend), React + TypeScript PWA (frontend), PostgreSQL 16; JWT-автентифікація (SimpleJWT).
- **Multi-tenant модель:** кожен клієнт – окремий `Business`; усі дані прив'язані до нього (NFR-004).
- **Процес розробки:** Scrum з двотижневими спринтами + Kanban з WIP = 1; GitHub Flow, злиття через Squash and merge.
- **Пріоритизація:** MVP = Must Have (US-001 – US-005, US-007); кілька торгових точок (US-012) – Won't Have.
- **Надійність реєстрації:** створення бізнесу і власника в одній транзакції, нормалізація email, валідатори паролів, throttling.
- **Якість:** рефакторинг за DRY/SRP, тести за AAA, перевірка тестів мутаціями, CI з порогом покриття 60 %.

## Використання ШІ у проєкті

Основний ШІ-асистент – Claude; всі результати перевірялись і доопрацьовувались вручну.

- **ЛР1:** генерація та порівняння 5 ідей проєкту.
- **ЛР2:** генерація User Stories, перевірка вимог на повноту й суперечності.
- **ЛР3:** первинна пріоритизація MoSCoW, оцінка Story Points, реєстр ризиків.
- **ЛР4:** деталізація сценарію процесу, перевірка BPMN-діаграми.
- **ЛР5:** генерація PlantUML-коду Use Case, Class, Sequence діаграм.
- **ЛР6:** генерація коду реєстрації та code review (знайдено 2 реальні дефекти).
- **ЛР7:** аналіз метрик і code smells, SOLID-аналіз, рефакторинг.
- **ЛР8:** генерація тест-кейсів і unit-тестів (1 false positive виявлено мутаціями).
- **ЛР9:** генерація GitHub Actions workflow.

## Що далі

- Sprint 2: US-004 «Прихід товару», US-005 «Продаж / списання», US-007 «Перегляд залишків».
- Frontend (React PWA) і E2E-тести; Continuous Delivery – автоматичне розгортання на Render після зеленого CI.
