# Отчёт по лабораторной работе №9

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет; локальный GitLab не подключён как remote в этом репозитории.

**Статус:** Git Flow и GitLab Flow выполнены в репозитории: ветки, MR, слияния и теги созданы, теги `v1.0.0` и `v1.0.1` на месте.

## Что сделано
- Git Flow (`0902_lab`): `develop`, `feature/user-authentication` (MR [#6](https://github.com/soMajoz/GITByhanovPIN/pull/6) в `develop`), `release/v1.0.0` (`chore(release): bump version to 1.0.0`) слит в `main` и `develop` с тегом `v1.0.0`, `hotfix/critical-bug` (`fix: resolve critical authentication bug`) слит в `main` и `develop` с тегом `v1.0.1`.
- GitLab Flow (`0902_gitlabflow-lab/`): `feature/add-calculator` (`feat: add calculator module`) слит в `main`. Ветки `staging` и `production` созданы от `main` и запушены.
- `COMPARISON.md`, `STRATEGIES.md`, `feature_flags.py`, `PRESENTATION.md` в `0902_lab/`.

## Отличия
- **Базовые коммиты.** Файлы лабы уже лежали в `main`, поэтому `develop`, `feature/user-authentication` и `hotfix/critical-bug` ответвлены от коммита, где этих файлов ещё не было. Содержимое совпадает с методичкой.
- **MR для `feature/add-calculator`.** Не создан: `calc.py` уже есть в `main`, GitHub не даёт открыть PR без различий. Слияние выполнено локально.
- **Ветки окружений** созданы, но деплой через Environments GitLab не выполнялся.

## Ответы на контрольные вопросы

1. Основные постоянные ветки Git Flow: **main** и **develop**.
2. **develop** собирает изменения следующего релиза, отдельно от стабильного main.
3. Ветка release создаётся от develop, правится, затем сливается в main (с тегом) и обратно в develop.
4. **Feature** ветвится от develop и сливается в него. **Hotfix** ветвится от main для срочного исправления production.
5. В GitLab Flow есть main, feature-ветки и ветки окружений staging и production.
6. Деплой идёт из ветки окружения или через джобы с `environment`.
7. Trunk-based — одна основная ветка main и короткоживущие feature-ветки.
8. Feature-флаги скрывают недоделанную функцию в production без отдельной ветки.
9. Для стартапа лучше Trunk-based или GitLab Flow: мало процессов и быстрые релизы.
10. Git Flow выбирают для больших команд и проектов с плановыми релизами и версиями.
