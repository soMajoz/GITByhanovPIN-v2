# Отчёт по лабораторной работе №3

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет.

**Статус:** выполнено частично. Remote `upstream` и синхронизация с ним выполнены через локальный bare-репозиторий. Fork на GitLab и Merge Request к внешнему проекту не выполнялись.

## Что сделано
- `upstream` добавлен как локальный bare-репозиторий `remotes/collab-project.git` (в папке ДЗ). В нём есть отдельный коммит `docs: add CONTRIBUTORS.md` с методичным содержимым (Иванов Иван — Ментор).
- `git fetch upstream` и `git merge --no-ff --allow-unrelated-histories upstream/main` в `main`. Конфликт add/add в `0302_lab/CONTRIBUTORS.md` разрешён по нашей версии. Результат запушен в `origin/main`.
- `CONTRIBUTORS.md`: строка «Быханов Михаил Сергеевич — Разработчик». `MY_CONTRIBUTION.md` с описанием вклада.
- `history.txt`: реальный вывод `git log --oneline --graph --all`.

## Отличия и не выполненное
- **Fork и MR.** В методичке форк делается в GitLab, а вклад отправляется через MR. Здесь upstream — локальный bare-репозиторий, поэтому MR не создавался, слияние выполнено локально.
- **Ветка `feature/add_contributor`** не создана: строка о студенте уже была в `CONTRIBUTORS.md`.
- **Исправление формата таблицы** (`fix: correct contributors table formatting`) не потребовалось: таблица уже корректна.
- **`CONTRIBUTORS.md` в upstream** использует пример из методички, в нашем репозитории пример заменён на «Учебный пример из методички».

## Ответы на контрольные вопросы

1. **fetch** загружает изменения из remote и не меняет рабочую ветку. **pull** загружает и сразу сливает с текущей веткой.
2. **upstream** — исходный репозиторий, из которого сделан fork. Его добавляют, чтобы получать изменения оригинала.
3. **Fork** — копия репозитория в своём аккаунте. **Merge Request** предлагает слить ветку в целевой проект после ревью.
4. **origin** — ваш репозиторий, **upstream** — исходный.
5. Синхронизация: `git fetch upstream`, `git checkout main`, `git merge upstream/main`, `git push origin main`.
6. Защита `main` (только через MR) в GitHub настраивается в Settings → Branches (branch protection rules). В GitLab — Protected Branches.
