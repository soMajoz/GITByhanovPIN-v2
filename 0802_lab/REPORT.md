# Отчёт по лабораторной работе №8

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена локально: remote-репозитории заменены bare-репозиториями, ссылок на GitLab нет.

**Статус:** submodules и LFS выполнены локально. Container Registry вынесен в отдельную папку, см. ниже.

## Что сделано
- Родительский проект `parent-project.git`, библиотека `shared-library.git`, submodule `libs/shared`. Клонирование проверено через `--recurse-submodules`.
- Обновление submodule: коммит `feat: add multiply function` в библиотеке, затем `chore: update shared-library submodule` в родителе.
- Git LFS: `.gitattributes` (`*.png`, `*.pdf` и др.), файлы `sample.png` и `document.pdf` по 10 МБ в LFS. Команды `git lfs ls-files` и `git lfs push --all` выполнены.
- Оба файла содержат одинаковые нули, поэтому у них один LFS-объект.

## Отличия и не выполненное
- Для submodule по пути `file://` понадобился `-c protocol.file.allow=always`.
- Контейнер-реестр лежит в `0802_container-registry-lab`: `Dockerfile`, `app.py`, `.gitlab-ci.yml` (build, test, publish). Репозиторий запушен. Docker-демон в системе не запущен, поэтому образ не собирался и джобы не выполнялись.
- Задание раздела 5 (несколько submodule, `git submodule update --remote`, Container Registry в CI) не выполнялось.

## Ответы на контрольные вопросы

1. **Submodule** — подключение внешнего репозитория как подкаталога, привязанного к конкретному коммиту.
2. `git submodule add <url> <path>`, затем коммит `.gitmodules` и указателя.
3. `git clone --recurse-submodules <url>` или `git submodule update --init --recursive`.
4. **Git LFS** хранит большие бинарные файлы вне основной истории, в репозитории остаются указатели.
5. `git lfs install`, затем `git lfs track "*.png"` и коммит `.gitattributes`.
6. Картинки, видео, архивы, PDF, PSD и другие бинарные файлы.
7. **Container Registry** — реестр Docker-образов в GitLab. Джоба CI собирает и публикует образ.
8. `docker login`, `docker build -t $CI_REGISTRY_IMAGE:$TAG .`, затем `docker push`.
9. **Submodules** хранят ссылку на чужой репозиторий и требуют отдельных коммитов. **Subtree** копирует код в основной репозиторий.
10. `docker pull $CI_REGISTRY_IMAGE:<tag>` в другом проекте, с логином в реестр при закрытом доступе.

## Локальный GitLab

В связи с недоступностью регистрации на gitlab.com из используемого региона
для серверной части выбран локальный GitLab Self-Managed. Подготовлен стенд
с GitLab, Runner и Container Registry: `../infra/gitlab/compose.yml`.
На момент подготовки Docker Engine остановлен и свободно около 1–2 ГиБ RAM,
поэтому стенд ещё не запущен. MR, CI/CD и серверные настройки пока не подтверждены.
