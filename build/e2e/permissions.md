<!-- BUILD из src/e2e/permissions.md.j2. Правим в src/, собираем tools/ai-build.py compile. -->
# 🔐 Разрешения для e2e: чтобы работало без вопросов

Без разрешений Claude Code спрашивает на каждую команду, и работа по шагам стоит, пока человек не ответит. Ниже —
что разрешить, чтобы AI писал e2e-тесты сам, и что запретить.

⚠️ Собирается по ходу работы над первым проектом; целиком этот набор ещё не проверяли.

Куда: `.claude/settings.json` проекта (общие, в git) или `.claude/settings.local.json` (свои, не в git). Разрешения —
в `permissions.allow`, запреты — в `permissions.deny`; запрет сильнее разрешения.

## 1. Основное: AI пишет e2e-тесты, человек коммитит

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "allow": [
      "Bash(npm ci)", "Bash(npm test*)", "Bash(npm run *)", "Bash(npx playwright *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(python3 -I */tools/test-docs.py *)"
    ]
  }
}
```

- `acceptEdits` — правки файлов без вопроса: тесты, классы экранов, документы тестов.
- `npm ci` — зависимости тестов; `npx playwright *` — прогон, отчёт, браузеры; `npm run *` — скрипты из `package.json`.
- git — только чтение: история, различия, файлы коммита.
- `test-docs.py` — документы тестов: имена, переименования, «Итого» плана.

## 2. Свой стенд в Docker

```json
"Bash(docker ps*)", "Bash(docker images*)", "Bash(docker logs *)", "Bash(docker compose *)",
"Bash(*/local-stand/up.sh*)", "Bash(*/local-stand/test.sh*)"
```

- `docker compose *` — поднять, остановить и посмотреть стенд, прогнать тесты в контейнере.
- `up.sh` — скрипт стенда: собрать и поднять всё одной командой; бэкенд и фронтенд собираются внутри Docker.
- `test.sh` — прогнать тесты в контейнере Playwright на поднятом стенде.

## 3. Без человека: ночью или в выходные

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Коммиты в рабочую ветку после полного прогона. Push — всегда человек.
- Днём, когда человек рядом, эти два лучше не давать: коммит — точка проверки.

## 4. Запретить

```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)", "Read(**/playwright/.auth/**)"
]
```

- Push, откат и удаление — только человек.
- `.env` — логины и пароли стенда; `playwright/.auth/` — сохранённая сессия входа. AI их не читает.

## Чего не давать

- `Bash(npx *)`, `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` целиком — это любая программа или любой
  запрос наружу. Разрешать по одной команде, как выше.
- Прогон на общем стенде с записью данных — только по просьбе человека.
