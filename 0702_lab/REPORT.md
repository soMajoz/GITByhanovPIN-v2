# Отчёт по лабораторной работе №702

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена локально: remote-репозитории заменены bare-репозиториями, ссылок на GitLab нет.

**Статус:** Node.js-приложение и `.gitlab-ci.yml` с окружениями готовы. Приложение проверено локально. Review Apps, Protected Environments и переменные GitLab требуют настройки в GitLab.

## Что сделано
- `package.json`, `index.js` (маршруты `/`, `/health`), `test.js`, `Dockerfile`.
- `.gitlab-ci.yml`: test, build_and_publish (только `main`), deploy_staging (автоматически на `main`), deploy_production (`when: manual`), у каждого `environment`.
- Ветка `feature/add-version-endpoint` с маршрутом `/version`. Локально проверены `/health`, `/version` и `/`.

## Не выполнено (нужен GitLab)
- Review App (`deploy_review`, `stop_review_app`) есть в методичке, но в этом отчёте не отправлялся.
- Protected Environments, переменные с областью видимости и откат через интерфейс не настраивались.
- `node_modules/` не добавлен в `.gitignore` и не закоммичен.

## Ответы на контрольные вопросы

1. **Environment** — метка места деплоя (staging, production). Типы: статические, динамические (`review/...`), Review Apps.
2. **Review App** — временное окружение для каждого MR, чтобы посмотреть изменения по ссылке.
3. Через `rules` с `$CI_PIPELINE_SOURCE == "merge_request_event"` и `environment: name: review/$CI_COMMIT_REF_NAME`.
4. `when: manual` на джобе деплоя.
5. Protected Environments: в Settings, CI/CD, Protected Environments ограничивают, кто может деплоить.
6. Отдельная джоба с `environment: action: stop`, связанная через `on_stop` с джобой деплоя.
7. Динамические окружения создаются под ветку или MR и удаляются автоматически.
8. Переменные ограничиваются полем Environment scope при создании.
9. История деплоев: Deployments, Environments. Откат — кнопка Rollback у предыдущего деплоя.
10. **Continuous Deployment** выкатывает каждый успешный коммит в production автоматически. **Continuous Delivery** готовит релиз автоматически, а в production выкатывает вручную.
