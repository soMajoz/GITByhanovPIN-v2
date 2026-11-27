# Отчёт по лабораторной работе №1002

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена локально: remote-репозитории заменены bare-репозиториями, ссылок на GitLab нет.

**Статус:** проект собран, тесты проходят (6 passed), flake8 и black без замечаний, тег `v1.0.0` создан. CI на GitLab, сборка Docker-образа и защита проекта требуют GitLab, Docker и участия студента.

## Что сделано
- Структура из методички: `src/` (FastAPI), `tests/`, `scripts/install-hooks.sh`, `Dockerfile`, `.gitlab-ci.yml`, `.gitignore`, `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE` (MIT).
- Git Flow: `main`, `develop`, `feature/add-categories` (эндпоинт `GET /categories` и тест), `release/v1.0.0` с `src/version.py` и тегом `v1.0.0`.
- Локальные проверки: `pytest` 6 passed, `flake8 src/`, `black --check src/ tests/`.

## Отличия и что осталось
- `docker-compose.yml` и `.pre-commit-config.yaml` из структуры не созданы.
- Даты в CHANGELOG поставлены сегодняшние (2026-11-27), а не из методички.
- В `LICENSE` и разделе «Автор» README указана группа-заглушка, её нужно заменить.
- Защита проекта, MR и пайплайн в GitLab выполняются студентом.

## Ответы на контрольные вопросы для защиты

1. Выбрана стратегия Git Flow: develop для разработки, release/v1.0.0 для выпуска, hotfix для срочных исправлений. Так видны версии и релизы.
2. Пайплайн: lint (flake8, black), test (pytest, покрытие), build (Docker), publish, deploy в staging (авто) и production (вручную).
3. Хуки в лабе 5 проверяют синтаксис Python и секреты (pre-commit), формат Conventional Commits (commit-msg), наличие `.gitlab-ci.yml` (pre-push).
4. Staging деплоится автоматически из main, production — вручную.
5. Пайплайн описан в `.gitlab-ci.yml`. Линтеры и тесты запускаются для каждого MR.
6. Тесты на pytest: корневой эндпоинт, health, создание и получение задач, 404 для несуществующей задачи, категории.
7. MR из feature в develop, ревью, слияние после зелёного CI.
8. Исключены `venv/`, `__pycache__/`, `.env` и ключи (`*.pem`, `*.key`), чтобы не попали в репозиторий.
9. Секреты хранятся в переменных окружения и в Protected/Masked переменных GitLab, а не в коде. Хук pre-commit блокирует явные пароли.
10. Следующие шаги: JWT-авторизация, PostgreSQL вместо словаря в памяти, интеграционные тесты.
