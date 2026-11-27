# Отчёт по лабораторной работе №10: итоговый проект todo-api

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
