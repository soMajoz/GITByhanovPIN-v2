# Отчёт по лабораторной работе №3: fork, upstream, Merge Request

**Статус:** модель fork/upstream воспроизведена на локальных bare-репозиториях. Настоящий GitLab, Merge Request и Code Review не выполнялись.

## Что сделано
- `collab-project-upstream.git` (исходный репозиторий) с `CONTRIBUTORS.md`.
- `collab-project-fork.git` (fork). Клон форка в `0302_lab`: remote `origin` указывает на fork, `upstream` на исходный репозиторий.
- Ветка `feature/add_contributor` отправлена в fork и слита в upstream с `--no-ff`. Затем синхронизация: `git fetch upstream`, `merge`, `push origin main`.
- Задание раздела 6: ветка `feature/calculator` с `calc.py` (`add(a, b)`), то же слияние, история в `history.txt`.

## Что не сделано и отличия
- Merge Request, комментарии Code Review и Protected Branches требуют GitLab и второго участника. Слияние выполнено вручную от имени maintainer.
- Правки по ревью не вносились: таблица в `CONTRIBUTORS.md` оформлена корректно, замечание из методички не воспроизводилось.
- Имя «Сидоров Сидор» взято из методички как пример, заменить на своё.
