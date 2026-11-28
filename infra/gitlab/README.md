# Локальный GitLab

Из-за региональных ограничений регистрация на gitlab.com недоступна. Для
лабораторных используется локальный GitLab Self-Managed.

Стенд запущен и проверен в Docker Desktop. Он публикует GitLab по адресу
`http://gitlab.localhost:8080`, SSH на порту `2222` и Container Registry на
порту `5050`. Данные хранятся в именованных Docker volumes.

Из этой папки:

```sh
docker compose config --quiet
docker compose up -d gitlab
docker compose ps
docker compose logs --tail 100 gitlab
```

После статуса healthy откройте http://gitlab.localhost:8080.
На Windows имя `gitlab.localhost` должно разрешаться в `127.0.0.1`.

Создайте Runner в UI, разрешите jobs без тегов, затем зарегистрируйте его:

```sh
docker compose --profile runner run --rm runner register --url http://gitlab.localhost:8080 --executor docker --docker-image python:3.11-slim --template-config /etc/gitlab-runner/template.toml
docker compose --profile runner up -d runner
```

Authentication token вводится интерактивно. Конфигурация с ним остаётся
в Docker volume. Runner использует Docker executor, privileged для Docker-in-
Docker и общую сеть `skv-lab`. `clone_url` в шаблоне направляет клонирование
проекта на внутренний адрес `http://gitlab:8080`.

В настройках CI/CD проекта задайте переменную `LAB` со значением `1002_lab`.
Она выбирает CI-конфигурацию в корневом `.gitlab-ci.yml`; для запуска другой
лабораторной укажите её папку в переменной `LAB` при создании pipeline.

HTTP Registry gitlab.localhost:5050 предназначен только для локального стенда;
в CI dind уже указан соответствующий insecure-registry. Для push с хоста
используйте внутреннюю сеть стенда или настройте HTTPS.
При переносе одной папки в отдельный GitLab-проект задайте LAB_DIR=.
Для Node.js замените пути cache 0702_lab/ на ./.

```sh
docker compose --profile runner stop
```

Остановка сохраняет данные. Успешные pipeline и публикацию образа подтверждайте
по результатам GitLab. Для независимого ревью требуется второй участник.
Protected Environments и approvals могут зависеть от редакции GitLab.

Документация: https://docs.gitlab.com/install/docker/installation/
и https://docs.gitlab.com/runner/register/ .
