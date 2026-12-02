# Отчёт по лабораторной работе №6

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет; локальный GitLab не подключён как remote в этом репозитории.

**Статус:** ветка `feature/add-health-check` выполнена по методичке: добавлена строка в `README.md`, коммит `docs: add health check description`, MR [#9](https://github.com/soMajoz/GITByhanovPIN/pull/9) слит в `main`.

## Что сделано
- `app.py` (Flask: `/` и `/health`), `tests/test_app.py`, `requirements.txt` в `0602_lab/`.
- `.github/workflows/lab06-ci.yml` с стадиями lint, build, test, deploy, `allow_failure` для `security_scan`, `workflow: rules`. Аналог на GitHub — `.github/workflows/lab06-ci.yml`.
- Ветка `feature/add-health-check` и MR #9 (GitHub Pull Request).

## Отличия
- **Артефакт сборки.** Методичка сохраняет `venv/`, в проекте артефакт — wheel-файлы зависимостей.
- **Тест.** В GitLab-задании запускается `tests/`, в проекте — `tests/test_app.py`.
- **Деплой.** `deploy_staging` вызывает локальный smoke-тест `scripts/smoke_deploy.py`, а не деплой на сервер.
- **Pipeline в GitLab** в этой работе не запускался и не проверен.

## Ответы на контрольные вопросы

1. **Runner** выполняет джобы. Типы: shared (общие для всех проектов) и specific (закреплённые за проектом).
2. **Stage** — группа джоб, которые выполняются параллельно. Стадии идут последовательно. **Job** — отдельная задача внутри стадии.
3. Кэш настраивается ключевым словом `cache:` с путями зависимостей, например `.cache/pip`.
4. **Артефакты** передают файлы между джобами и доступны для скачивания из интерфейса.
5. MR-пайплайн запускается для изменений в MR. Branch-пайплайн запускается на каждый push в ветку.
6. `when: manual` ставит джобу на ручной запуск кнопкой в интерфейсе.
7. `workflow: rules` задаёт, когда вообще создаётся пайплайн. Правило `$CI_COMMIT_TAG` с `when: never` не даёт тегу запустить новый пайплайн.
8. Переменные задаются в Settings, CI/CD, Variables, с флагами Protected и Masked.
9. `allow_failure: true` позволяет джобе упасть, не останавливая пайплайн.
10. Расписание задаётся в CI/CD, Schedules, с cron-выражением.
