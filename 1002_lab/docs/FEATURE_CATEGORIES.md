# Категории задач

Ветка `feature/add-categories` добавляет эндпоинт `GET /categories`.

- Возвращает отсортированный список уникальных значений поля `category` среди всех задач.
- Поле `category` задаётся при создании задачи (по умолчанию `general`).
- Покрыто тестом `tests/test_main.py::test_get_categories`.
