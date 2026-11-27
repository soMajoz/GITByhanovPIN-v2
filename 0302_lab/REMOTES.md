# Работа с remotes и Merge Request

```bash
git remote -v
git remote add upstream <url исходного репозитория>
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

MR: push ветки в fork, затем New merge request (source `feature/...`, target `main`).
Защита `main`: Settings → Repository → Protected Branches, merge — Maintainers, push — No one.
