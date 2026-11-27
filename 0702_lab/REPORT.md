# Отчёт по лабораторной работе №7: окружения и управление деплоем

**Статус:** Node.js-приложение и `.gitlab-ci.yml` с окружениями готовы. Приложение проверено локально. Review Apps, Protected Environments и переменные GitLab требуют настройки в GitLab.

## Что сделано
- `package.json`, `index.js` (маршруты `/`, `/health`), `test.js`, `Dockerfile`.
- `.gitlab-ci.yml`: test, build_and_publish (только `main`), deploy_staging (автоматически на `main`), deploy_production (`when: manual`), у каждого `environment`.
- Ветка `feature/add-version-endpoint` с маршрутом `/version`. Локально проверены `/health`, `/version` и `/`.

## Не выполнено (нужен GitLab)
- Review App (`deploy_review`, `stop_review_app`) есть в методичке, но в этом отчёте не отправлялся.
- Protected Environments, переменные с областью видимости и откат через интерфейс не настраивались.
- `node_modules/` не добавлен в `.gitignore` и не закоммичен.
