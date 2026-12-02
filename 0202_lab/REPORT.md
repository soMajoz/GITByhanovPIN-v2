# Отчёт по лабораторной работе №2

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN на GitHub (`origin`). Подключения к gitlab.com нет; локальный GitLab не подключён как remote. Merge Request оформлены как Pull Request на GitHub: [#4](https://github.com/soMajoz/GITByhanovPIN/pull/4) (`feature/database`) и [#5](https://github.com/soMajoz/GITByhanovPIN/pull/5) (`release/v1.0`).

**Статус:** части 1 и 2 и задание раздела 5 выполнены. Все операции есть в истории репозитория, `history.txt` — реальный вывод `git log --oneline --graph --all`.

## Что сделано
- Часть 1: `features.txt`, ветка `feature/payment` (коммит payment), ветка `feature/notifications`, слияние `feature/payment` с `--no-ff`, слияние `feature/notifications` с конфликтом и разрешением (`merge: resolve conflict between payment and notifications`).
- Часть 2: ветка `feature/database`, конфликтующий коммит в `main` (`fix(db): change default database to MySQL`), `git rebase main` с конфликтом в `config.txt` и `git rebase --continue`, MR #4 слит в `main`.
- Git Flow-практика: ветка `release/v1.0` с `version.txt` (`chore(release): bump version to 1.0.0`), MR #5 слит в `main`.
- Задание раздела 5:
  1. `feat: add first feature` на `main`.
  2. `feat: add second feature` на `main`.
  3. Ветка `feature/third` с коммитом `feat: add third feature`.
  4. `git diff HEAD~2 HEAD > diff.txt`.
  5. Откат коммита второй фичи через `git revert` и коммит `feat: add fixed feature`.
  6. Rebase `feature/third` на `main`, конфликт в `features.txt`, разрешён.
  7. `--no-ff` слияние `feature/third` в `main`.
  8. Ветка релиза — см. отличия.

## Отличия и решения
- **Конфликт в `config.txt`.** В `main` уже стояла строка `database: MySQL`, поэтому коммит методички `database: MySQL` оказался бы пустым и конфликта бы не было. На `main` записано `database: MySQL 8.0`. В разрешённом конфликте оставлены `database: MySQL 8.0` и `database: PostgreSQL`; SQLite из ветки удалён.
- **Ветка `release` (задание 8).** Создать её нельзя: существует `release/v1.0`, и git не допускает `refs/heads/release` рядом с `refs/heads/release/...`. Используется `release/v1.0`.
- **Откат (задание 5).** Выполнен через `git revert`, а не `reset --hard`: коммиты уже опубликованы в `origin`, переписывать историю не нужно.
- **Слияние `feature/third` (задание 7).** Выполнено через `--no-ff`, потому что в `main` уже были новые коммиты (revert и исправление). Fast-forward был бы невозможен.
- **Публикация.** Ветки `feature/payment`, `feature/notifications`, `feature/database`, `release/v1.0` отправлены в `origin` командой `git push origin --all`.

## Ответы на контрольные вопросы

1. **Ветка** — подвижный указатель на коммит. Технически это файл в `.git/refs/heads/` с хешем коммита.
2. **merge** создаёт коммит слияния и сохраняет историю веток. **rebase** переносит коммиты поверх другой базы и делает историю линейной. Merge безопаснее для общих веток, rebase — для своих локальных.
3. **Конфликт** возникает, когда две ветки меняют одни и те же строки. Git не может выбрать версию сам.
4. Конфликт разрешают вручную: убирают маркеры, оставляют нужный текст, затем `git add` и `git commit`. `<<<<<<< HEAD` — текущая ветка, `=======` — разделитель, `>>>>>>> branch` — сливаемая ветка.
5. **reset** двигает указатель ветки назад и переписывает историю. **revert** создаёт новый коммит, отменяющий изменения, и историю не трогает. revert — для общих веток, reset — для локальных.
6. **Fast-forward** сдвигает указатель вперёд, если ветка — прямой потомок. **Трёхстороннее** слияние создаёт коммит слияния из двух веток и их общего предка.
7. **release** фиксирует версию для выпуска и даёт время на исправления, не блокируя develop.
8. `git push --all origin` отправляет все локальные ветки.
9. Rebase на общей ветке переписывает хеши коммитов, и у других участников история расходится.
