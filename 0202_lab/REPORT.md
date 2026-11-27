# Отчёт по лабораторной работе №2: ветвление, слияние, конфликты, rebase

**Статус:** Часть 1, Часть 2 и задание раздела 5 выполнены локально. Merge Request не создавался (нет GitLab).

## Что сделано
- Ветки `feature/payment`, `feature/notifications`, `feature/database`, `feature/third`, `release/v1.0`.
- Слияние без конфликта (`--no-ff`). Слияние с конфликтом и ручное разрешение (`merge: resolve conflict...`).
- Rebase `feature/database` на `main` с конфликтом и `rebase --continue`.
- Задание раздела 5: коммиты first/second/third, `diff.txt`, откат через `git revert`, rebase `feature/third` на `main`, fast-forward слияние в `main`.
- История сохранена в `history.txt`. Ветки отправлены на `remotes/hello-git.git`.

## Отличия и решения
- В конфликте `config.txt` оставлены все три строки (MySQL, SQLite, PostgreSQL). Выбор студента.
- Ветку `release` из задания 8 создать нельзя: уже существует `release/v1.0`, и git не допускает `refs/heads/release` рядом с `release/...`. Используется `release/v1.0`.
- Откат выполнен через `git revert`, а не `reset --hard`: история уже отправлена на remote.
