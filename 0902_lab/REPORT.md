# Отчёт по лабораторной работе №9: Git Flow и GitLab Flow

**Статус:** Git Flow и GitLab Flow выполнены локально. Ветки окружений и Merge Request не создавались.

## Что сделано
- Git Flow (`0902_lab`): `develop`, `feature/user-authentication`, `release/v1.0.0` (тег `v1.0.0`), `hotfix/critical-bug` (тег `v1.0.1`). Все слияния `--no-ff`, ветки отправлены на remote.
- `COMPARISON.md` в корне проекта с таблицей сравнения стратегий.
- GitLab Flow (`0902_gitlabflow-lab`): `feature/add-calculator` с `calc.py`, `.gitlab-ci.yml` (test, deploy_staging, deploy_production manual), слияние в `main`.
- Проверка: `calc.py`, `add(1, 2) == 3`.

## Отличия
- Таблица в `COMPARISON.md` сокращена, раздел «Рекомендации» из методички перенесён не полностью.
- Файл `STRATEGIES.md` из задания 9 не создавался.
- Ветки `staging` и `production` для GitLab Flow не созданы. В методичке деплой идёт через окружения GitLab.
