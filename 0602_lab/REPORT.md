# Отчёт по лабораторной работе №6: многостадийный CI/CD для Flask-приложения

**Статус:** приложение, тесты и `.gitlab-ci.yml` готовы. Тесты и lint проверены локально. Пайплайн на GitLab не запускался.

## Что сделано
- `app.py` (Flask: `/` и `/health`), `tests/test_app.py` (2 теста), `requirements.txt`.
- `.gitlab-ci.yml`: стадии lint, build (артефакт `venv/`), test (JUnit-отчёт), deploy_staging (manual, только `main`), security_scan (`allow_failure`), `workflow: rules` (не запускать на тегах), `rules` для MR.
- Локально: `pytest` дал 2 passed. `flake8 app.py --max-line-length=120` без замечаний после исправления.
- Ветка `feature/add-health-check` с изменением README отправлена. MR не создавался.

## Отличия
- Первая версия `app.py` не проходила flake8 (неиспользуемый `import os`, пустые строки). Исправлено отдельным коммитом `fix: satisfy flake8 ...`, чтобы lint-джоба была зелёной.
- Образ `python:3.11-slim` используется, как в методичке. Артефакт `venv/` в методичке не наполняется, он оставлен без изменений.
