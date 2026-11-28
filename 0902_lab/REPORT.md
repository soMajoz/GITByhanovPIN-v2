# Отчёт по лабораторной работе №9

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Регистрация на gitlab.com недоступна из используемого региона; локальный GitLab Self-Managed используется как серверная платформа (инструкция: `../infra/gitlab/README.md`).

**Статус:** Git Flow описан в локальной истории; pipeline №8 проверил тест GitLab Flow. Ветки `staging`/`production` и Merge Request в локальном GitLab не создавались.

## Что сделано
- Git Flow (`0902_lab`): операции с `develop`, `feature/user-authentication`, `release/v1.0.0` и `hotfix/critical-bug` описаны в истории. В текущих remotes эти ветки не опубликованы; доступны только в материалах лабораторной.
- `COMPARISON.md` в корне проекта с таблицей сравнения стратегий.
- GitLab Flow (`0902_gitlabflow-lab`): `feature/add-calculator` с `calc.py`, `.gitlab-ci.yml` (test, deploy_staging, deploy_production manual), слияние в `main`.
- Проверка: `calc.py`, `add(1, 2) == 3`.

## Отличия
- В `COMPARISON.md` перенесены таблица и рекомендации из методички.
- `STRATEGIES.md`, пример feature-флага и презентация сравнения стратегий присутствуют.
- Ветки `staging` и `production` для GitLab Flow не созданы. В методичке деплой идёт через окружения GitLab.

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
