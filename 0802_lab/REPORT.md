# Отчёт по лабораторной работе №8: submodules и Git LFS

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
