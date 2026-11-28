# Отчёт по лабораторной работе №8

**Студент:** Быханов Михаил Сергеевич
**Группа:** ПИН-б-о-24-1
**Дисциплина:** Системы контроля версий

## Сведения о студенте и выполнении

Регистрация на gitlab.com недоступна из используемого региона; локальный GitLab Self-Managed используется как серверная платформа (инструкция: `../infra/gitlab/README.md`).

**Статус:** submodule и LFS проверены с локальным GitLab; pipeline №7 сборки, тестирования и публикации Container Registry завершился успешно.

## Что сделано
- `0802_lab/libs/shared` — git-submodule из локального проекта `root/shared-library`. Клонирование родительского проекта с `--recurse-submodules` проверено.
- Коммит `feat: add multiply function` отправлен в библиотеку; родительский gitlink указывает на этот коммит.
- Git LFS: `.gitattributes` (`*.png`, `*.pdf` и др.), файлы `sample.png` и `document.pdf` по 10 МБ в LFS. Команды `git lfs ls-files` и `git lfs push --all` выполнены.
- Оба файла содержат одинаковые нули, поэтому у них один LFS-объект.

## Отличия и не выполненное
- URL submodule указывает на локальный GitLab; его clone URL не доступен без запущенного стенда.
- Container Registry реализован в `0802_container-registry-lab`; pipeline №7 собрал, протестировал и опубликовал образ в локальный реестр.
- Задание с несколькими submodule и обновлением через `git submodule update --remote` не выполнялось.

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
