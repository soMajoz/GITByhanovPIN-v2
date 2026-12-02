# Отчёт по лабораторной работе №8

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Работа выполнена в репозитории GITByhanovPIN. `origin` — GitHub. Подключения к gitlab.com нет; локальный GitLab не подключён как remote в этом репозитории.

**Статус:** LFS и submodule выполнены. Библиотека `shared-library` — отдельный репозиторий [soMajoz/shared-library](https://github.com/soMajoz/shared-library) (коммиты `feat: initial library implementation`, `feat: add multiply function`). Submodule `0802_lab/libs/shared` указывает на него.

## Что сделано
- Git LFS: `.gitattributes` (`*.png`, `*.pdf`, `*.jpg`, `*.jpeg`, `*.gif`, `*.psd`, `*.zip`, `*.mp4`). Файлы `sample.png` и `document.pdf` по 10 МБ хранятся как LFS-указатели (`git lfs ls-files` показывает оба).
- Submodule `libs/shared` записан в `.gitmodules` и в дереве как gitlink.
- Контейнер-реестр: `0802_container-registry-lab/` (Dockerfile, app.py, requirements.txt). CI на GitHub — `.github/workflows/lab08-ci.yml`: сборка, тест образа на PR, публикация в `ghcr.io` на `main`.

## Не выполнено
- Второй submodule `shared-assets`, submodule из стороннего репозитория, `git submodule update --remote` в CI.
- `*.mp3` в `.gitattributes`, проверка LFS в CI.
- Использование образа из другого проекта.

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
