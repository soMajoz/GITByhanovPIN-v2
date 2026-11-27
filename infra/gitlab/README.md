# Локальный GitLab

Регистрация на gitlab.com недоступна, поэтому для лабораторных подготовлен
локальный GitLab Self-Managed с Runner и Container Registry.

Стенд пока не запускался: Docker Engine остановлен, свободно около 1–2 ГиБ RAM.
Для запуска освободите ресурсы (GitLab требуется минимум 8 ГиБ памяти,
CI jobs — дополнительно) и запустите Docker с Linux containers.
GitLab Docker официально поддерживает Linux; при проблемах Docker Desktop
используйте Debian VM. Данные сохраняются в именованных Docker volumes.

Из этой папки:

```sh
docker compose config --quiet
docker compose up -d gitlab
docker compose ps
docker compose logs --tail 100 gitlab
```

После статуса healthy откройте http://gitlab.localhost:8080.
Если имя не разрешается, добавьте 127.0.0.1 gitlab.localhost в hosts.
Первый вход: root; начальный пароль смотрится локально командой
`docker compose exec gitlab cat /etc/gitlab/initial_root_password`.
Смените его; не включайте пароль в Git или отчёт.
Создайте локального пользователя студента и учебные проекты.

Создайте Runner в UI, разрешите jobs без тегов, затем зарегистрируйте его:

```sh
docker compose --profile runner run --rm runner register --url http://gitlab.localhost:8080 --executor docker --docker-image python:3.11-slim --template-config /etc/gitlab-runner/template.toml
docker compose --profile runner up -d runner
```

Authentication token вводится интерактивно. Конфигурация с ним остаётся
в Docker volume. Runner использует privileged dind и общую сеть skv-lab.
HTTP Registry gitlab.localhost:5050 предназначен только для локального стенда;
в CI dind уже указан соответствующий insecure-registry. Для push с хоста
этот адрес нужно отдельно разрешить в Docker Engine, либо настроить HTTPS.
Автоматически настройки Docker хоста не менялись.

В основном проекте переменная LAB выбирает CI лабораторной (по умолчанию 1002_lab).
При переносе одной папки в отдельный GitLab-проект задайте LAB_DIR=.
Для Node.js замените пути cache 0702_lab/ на ./.

```sh
docker compose --profile runner stop
```

Остановка сохраняет данные. Успешные MR/CI/Registry нужно подтвердить после
реального запуска. Для независимого ревью нужен реальный второй участник.
Protected Environments и approvals могут зависеть от лицензии GitLab.

Документация: https://docs.gitlab.com/install/docker/installation/
и https://docs.gitlab.com/runner/register/ .
