# Todo API — REST API для управления задачами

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
