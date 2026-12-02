# Git Hooks и GitLab CI/CD

Быханов Михаил Сергеевич, группа ПИН-б-о-24-1.

```sh
bash scripts/install-hooks.sh
python test.py
```

Хуки проверяют синтаксис Python, секреты, Markdown и формат сообщения коммита.
post-commit сохраняет уведомление в commit.log. CI содержит lint, test, build,
проверку Markdown и security_scan. Pipeline лабораторной проверен в локальном GitLab.

[![lab05 pipeline](https://github.com/soMajoz/GITByhanovPIN/actions/workflows/lab05-ci.yml/badge.svg)](https://github.com/soMajoz/GITByhanovPIN/actions/workflows/lab05-ci.yml)
