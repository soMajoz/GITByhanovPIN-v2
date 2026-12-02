# Отчёт по лабораторной работе №10

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет; локальный GitLab не подключён как remote в этом репозитории.

**Статус:** структура и CI на месте. Ветка `develop` и MR `feature/add-categories` [#7](https://github.com/soMajoz/GITByhanovPIN/pull/7) выполнены в `develop`. Релиз `v1.0.0` и тег не повторялись — см. отличия.

## Что сделано
- Структура из методички: `src/` (FastAPI), `tests/`, `scripts/`, `docs/`, `Dockerfile`, `.gitignore`, `.env.example`, `.pre-commit-config.yaml`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`. CI — `.github/workflows/lab10-ci.yml`.
- Ветка `develop`: коммит `feat: initial project setup with FastAPI` без `docs/FEATURE_CATEGORIES.md` и `src/version.py`.
- Ветка `feature/add-categories`: коммит `feat: add categories management` с `docs/FEATURE_CATEGORIES.md`. MR #7 слит в `develop`.

## Отличия
- **Релиз `release/v1.0.0` и тег `v1.0.0`.** Уже созданы в лабе 9 с тем же именем, git не допускает повторного создания. Лаба 10 их не повторяет.
- **`docker-compose.yml`** использует `.env.example` в `env_file`, а не `.env`.
- **Даты в `CHANGELOG.md`** — 2026-11-27, методичка указывает 2026-12-15.
- **Хуки** `1002_lab/.githooks` ссылаются на скрипты лабы 5 (`0502_lab/scripts/check-staged.py`), а не на свои.
- **Бейджи** pipeline и coverage в README не добавлены.

## Ответы на контрольные вопросы для защиты

1. Выбрана стратегия Git Flow: develop для разработки, release/v1.0.0 для выпуска, hotfix для срочных исправлений. Так видны версии и релизы.
2. Пайплайн: lint (flake8, black), test (pytest, покрытие), build (Docker), publish, deploy в staging (авто) и production (вручную).
3. Хуки в лабе 5 проверяют синтаксис Python и секреты (pre-commit), формат Conventional Commits (commit-msg), наличие `.github/workflows/lab10-ci.yml` (pre-push).
4. Staging деплоится автоматически из main, production — вручную.
5. Пайплайн описан в `.github/workflows/lab10-ci.yml`. Линтеры и тесты запускаются для каждого MR.
6. Тесты на pytest: корневой эндпоинт, health, создание и получение задач, 404 для несуществующей задачи, категории.
7. MR из feature в develop, ревью, слияние после зелёного CI.
8. Исключены `venv/`, `__pycache__/`, `.env` и ключи (`*.pem`, `*.key`), чтобы не попали в репозиторий.
9. Секреты хранятся в переменных окружения и в Protected/Masked переменных GitLab, а не в коде. Хук pre-commit блокирует явные пароли.
10. Следующие шаги: JWT-авторизация, PostgreSQL вместо словаря в памяти, интеграционные тесты.

## Описание проекта

## Описание проекта

REST API для управления задачами с поддержкой категорий.

**Стек технологий:**
- **Язык:** Python 3.11
- **Фреймворк:** FastAPI
- **Контейнеризация:** Docker
- **CI/CD:** GitLab CI/CD
- **Тестирование:** pytest

## Функциональность

- Создание, чтение и удаление задач (обновление не реализовано)
- Фильтрация по категории
- Управление категориями

## Установка и запуск

```bash
git clone https://github.com/soMajoz/GITByhanovPIN.git
cd GITByhanovPIN/1002_lab
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
pip install -r requirements.txt
uvicorn src.main:app --reload
```

### Запуск через Docker

```bash
docker build -t todo-api .
docker run -p 8000:8000 todo-api
```

## CI/CD

1. **Линтинг** — flake8, black
2. **Тестирование** — pytest
3. **Сборка** — Docker-образ
4. **Публикация** — Container Registry
5. **Деплой** — staging (автоматически), production (вручную)

## Структура проекта

```
todo-api/
├── src/               # Исходный код
├── tests/             # Тесты
├── scripts/           # Скрипты (install-hooks.sh)
├── Dockerfile
├── requirements.txt
├── .github/workflows/lab10-ci.yml
└── README.md
```

## Лицензия

MIT License

## Автор

Быханов Михаил Сергеевич, группа ПИН-б-о-24-1

## Проверка и хуки

```bash
python -m pytest tests/ -v
bash scripts/install-hooks.sh
```

Категории — список категорий существующих задач, а не отдельный CRUD. Данные хранятся в памяти и теряются при перезапуске. JWT и PostgreSQL не реализованы.
