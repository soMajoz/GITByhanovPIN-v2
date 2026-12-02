# Отчёт по лабораторной работе №3

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет.

**Статус:** выполнено. Fork, upstream, ветка с вкладом, Pull Request и слияние выполнены. Fork — `soMajoz/Hello-World` (оригинал `octocat/Hello-World`), PR [#1](https://github.com/soMajoz/Hello-World/pull/1) слит в ветку `master` форка.

## Что сделано
- `upstream` добавлен как локальный bare-репозиторий `remotes/collab-project.git` (в папке ДЗ). В нём есть отдельный коммит `docs: add CONTRIBUTORS.md` с методичным содержимым (Иванов Иван — Ментор).
- `git fetch upstream` и `git merge --no-ff --allow-unrelated-histories upstream/main` в `main`. Конфликт add/add в `0302_lab/CONTRIBUTORS.md` разрешён по нашей версии. Результат запушен в `origin/main`.
- `CONTRIBUTORS.md`: строка «Быханов Михаил Сергеевич — Разработчик». `MY_CONTRIBUTION.md` с описанием вклада.
- `history.txt`: реальный вывод `git log --oneline --graph --all`.

## Отличия и не выполненное
- **Fork.** Форк `soMajoz/Hello-World`. Ветка по умолчанию в оригинале — `master`, поэтому работа идёт в `master`.
- **Upstream в основном репозитории** — локальный bare-репозиторий `remotes/collab-project.git`, он не привязан к GitHub.
- **Ветка `feature/add_contributor`** в форке: коммиты `docs: add self to contributors` и `fix: correct contributors table formatting`. PR #1 в форке.
- **Исправление формата таблицы** (`fix: correct contributors table formatting`) не потребовалось: таблица уже корректна.
- **`CONTRIBUTORS.md` в upstream** использует пример из методички, в нашем репозитории пример заменён на «Учебный пример из методички».

## Ответы на контрольные вопросы

1. **fetch** загружает изменения из remote и не меняет рабочую ветку. **pull** загружает и сразу сливает с текущей веткой.
2. **upstream** — исходный репозиторий, из которого сделан fork. Его добавляют, чтобы получать изменения оригинала.
3. **Fork** — копия репозитория в своём аккаунте. **Merge Request** предлагает слить ветку в целевой проект после ревью.
4. **origin** — ваш репозиторий, **upstream** — исходный.
5. Синхронизация: `git fetch upstream`, `git checkout main`, `git merge upstream/main`, `git push origin main`.
6. Защита `main` (только через MR) в GitHub настраивается в Settings → Branches (branch protection rules). В GitLab — Protected Branches.
