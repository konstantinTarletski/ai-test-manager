<!-- BUILD из src/_permissions.md.j2 + src/e2e-permissions.md.j2; текст вне меток FROM — из src/_permissions.md.j2. Правим в src/, собираем tools/ai-build.py compile. -->
# 🔐 Разрешения<!-- FROM src/e2e-permissions.md.j2, блок title --> для e2e<!-- /FROM title -->: чтобы работало без вопросов

Без разрешений Claude Code спрашивает на каждую команду, и работа по шагам стоит, пока человек не ответит. Ниже —
что разрешить, чтобы AI <!-- FROM src/e2e-permissions.md.j2, блок who -->писал e2e-тесты<!-- /FROM who --> сам, и что запретить.

⚠️ <!-- FROM src/e2e-permissions.md.j2, блок status -->Собирается по ходу работы над первым проектом<!-- /FROM status -->; целиком этот набор ещё не проверяли.

Куда: `.claude/settings.json` проекта (общие, в git) или `.claude/settings.local.json` (свои, не в git). Разрешения —
в `permissions.allow`, запреты — в `permissions.deny`; запрет сильнее разрешения.

## 1. Основное: AI пишет <!-- FROM src/e2e-permissions.md.j2, блок tests -->e2e-тесты<!-- /FROM tests -->, человек коммитит

<!-- FROM src/e2e-permissions.md.j2, блок allow_build; src/e2e-permissions.md.j2, блок allow_more: строки в коде -->
```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "additionalDirectories": ["<репозиторий части>"],
    "allow": [
      "Bash(npm ci)", "Bash(npm test*)", "Bash(npm run *)", "Bash(npx playwright *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(docker ps*)", "Bash(docker images*)", "Bash(docker logs *)", "Bash(docker compose *)",
      "Bash(*/local-stand/up.sh*)", "Bash(*/local-stand/test.sh*)",
      "Bash(python3 -I */tools/test-docs.py *)",
      "Edit(/<репозиторий части>/**)", "Write(/<репозиторий части>/**)"
    ]
  }
}
```
<!-- /FROM -->

- `acceptEdits` — правки файлов без вопроса: тесты, <!-- FROM src/e2e-permissions.md.j2, блок edits -->классы экранов<!-- /FROM edits -->, документы тестов.
  <!-- FROM src/e2e-permissions.md.j2, блок allow_build_notes -->
- `npm ci` — зависимости тестов; `npx playwright *` — прогон, отчёт, браузеры; `npm run *` — скрипты из `package.json`.
  <!-- /FROM allow_build_notes -->
- git — только чтение: история, различия, файлы коммита.
  <!-- FROM src/e2e-permissions.md.j2, блок allow_more_notes -->
- `docker compose *` — поднять, остановить и посмотреть свой стенд, прогнать тесты в контейнере.
- `up.sh` — скрипт стенда: собрать и поднять всё одной командой; бэкенд и фронтенд собираются внутри Docker.
- `test.sh` — прогнать тесты в контейнере Playwright на поднятом стенде.
  <!-- /FROM allow_more_notes -->
- `test-docs.py` — документы тестов: имена, переименования, «Итого» плана.
- Репозиторий на диске Windows, а работа из WSL → то же для Windows-git: `Bash(cmd.exe /c "git status*)` и т. д.
- `additionalDirectories`, `Edit`, `Write` — репозиторий части вне папки, где запущена сессия (например, подключён
  ссылкой в `project-repos/`): без них — вопрос на каждую правку там. Путь — абсолютный, оба: через ссылку и
  настоящий (`readlink -f`).

## 2. Анализ качества: mutation testing

```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)"
```

- Клон на каждую точку и переход на её коммит. `checkout` — только в клонах: в рабочей копии он сменил бы ветку.

## 3. Без человека: ночью или в выходные

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Коммиты в рабочую ветку после <!-- FROM src/e2e-permissions.md.j2, блок commit_after -->полного прогона<!-- /FROM commit_after -->. Push — всегда человек.
- Днём, когда человек рядом, эти два лучше не давать: коммит — точка проверки.

## 4. Запретить

<!-- FROM src/e2e-permissions.md.j2, блок deny_more: строки в коде -->
```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)",
  "Read(**/playwright/.auth/**)"
]
```
<!-- /FROM -->

- Push, откат и удаление — только человек.
  <!-- FROM src/e2e-permissions.md.j2, блок deny_notes -->
- `.env` — логины и пароли стенда; `playwright/.auth/` — сохранённая сессия входа. AI их не читает.
- Запрет `.env.*` закрывает и `.env.example`: новые переменные AI пишет в главный файл (`MAIN`), в пример их переносит
  человек.
  <!-- /FROM deny_notes -->

## Чего не давать

  <!-- FROM src/e2e-permissions.md.j2, блок dont_give -->
- `Bash(npx *)`, `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` целиком — это любая программа или любой
  запрос наружу. Разрешать по одной команде, как выше.
  <!-- /FROM dont_give -->
- Доступ к трекеру и wiki на запись — только по просьбе человека.
  <!-- FROM src/e2e-permissions.md.j2, блок dont_more -->
- Прогон на общем стенде с записью данных — только по просьбе человека.
  <!-- /FROM dont_more -->
