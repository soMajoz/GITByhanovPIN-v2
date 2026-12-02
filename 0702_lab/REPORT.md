# Отчёт по лабораторной работе №7

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет; локальный GitLab не подключён как remote в этом репозитории.

**Статус:** ветка `feature/add-version-endpoint` выполнена: MR [#10](https://github.com/soMajoz/GITByhanovPIN/pull/10) слит в `main`. Review App, Protected Environments и откат через интерфейс GitLab не выполнены.

## Что сделано
- `package.json`, `index.js` (маршруты `/`, `/health`, `/version`), `test.js`, `Dockerfile` в `0702_lab/`.
- Ветка `feature/add-version-endpoint`: коммит `feat: add application with staging and production environments` (приложение без маршрута `/version`) и коммит `feat: add /version endpoint` (маршрут). Так diff совпадает с шагом 9 методички.
- CI на GitHub: `.github/workflows/lab07-ci.yml` (test, сборка образа в `ghcr.io`, staging, production вручную).

## Не выполнено
- Review App (`deploy_review`, `stop_review_app`) и MR-пайплайн в GitLab.
- Protected Environments, переменные с областью видимости, откат через интерфейс.
- `node_modules/` исключён корневым `.gitignore`.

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
