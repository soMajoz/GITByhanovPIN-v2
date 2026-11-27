# Отчёт по лабораторной работе №5: Git Hooks и GitLab CI/CD

**Статус:** хуки и `.gitlab-ci.yml` написаны и проверены локально. Пайплайн на GitLab не запускался (нет Runner и аккаунта).

## Что сделано
- `pre-commit` (синтаксис Python, поиск секретов), `commit-msg` (Conventional Commits), `pre-push`. Установлены в `.git/hooks`, копии лежат в `.githooks/`.
- Проверка хуков: синтаксическая ошибка отклоняет коммит, `add test file` отклоняется, `feat: ...` принимается.
- `scripts/install-hooks.sh` выполнен успешно.
- `.gitlab-ci.yml` (стадии lint, test, build). Локально `test.py` проходит, `py_compile` всех файлов без ошибок.

## Отличия
- В методичке `pre-commit` завершается `exit 0` до проверки секретов, поэтому для коммитов без `.py` секреты не проверялись. Блоки объединены так, что проверка секретов выполняется всегда.
- Python на Windows: `test.py` с эмодзи требует `PYTHONIOENCODING=utf-8`. На Linux в CI это не нужно.
- MR и Protected Branches не настраивались (нужен GitLab).
