<!-- BUILD из src/_permissions.md.j2 + src/frontend-permissions.md.j2; текст вне меток FROM — из src/_permissions.md.j2. Правим в src/, собираем tools/ai-build.py compile. -->
# 🔐 Разрешения<!-- FROM src/frontend-permissions.md.j2, блок title --> для фронтенда<!-- /FROM title -->: чтобы работало без вопросов

Без разрешений Claude Code спрашивает на каждую команду, и работа по шагам стоит, пока человек не ответит. Ниже —
что разрешить, чтобы AI <!-- FROM src/frontend-permissions.md.j2, блок who -->писал фронтенд-тесты<!-- /FROM who --> сам, и что запретить.

⚠️ <!-- FROM src/frontend-permissions.md.j2, блок status -->Собрано по бэкенду и e2e, на фронтенде ещё не работало<!-- /FROM status -->; целиком этот набор ещё не проверяли.

Куда: `.claude/settings.json` проекта (общие, в git) или `.claude/settings.local.json` (свои, не в git). Разрешения —
в `permissions.allow`, запреты — в `permissions.deny`; запрет сильнее разрешения.

## 1. Основное: AI пишет <!-- FROM src/frontend-permissions.md.j2, блок tests -->фронтенд-тесты<!-- /FROM tests -->, человек коммитит

<!-- FROM src/frontend-permissions.md.j2, блок allow_build: строки в коде -->
```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "additionalDirectories": ["<репозиторий части>"],
    "allow": [
      "Bash(npm ci)", "Bash(npm test*)", "Bash(npm run *)", "Bash(npx vitest *)", "Bash(npx jest *)",
      "Bash(python3 -I */tools/frontend-coverage.py *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(python3 -I */tools/test-docs.py *)",
      "Edit(/<репозиторий части>/**)", "Write(/<репозиторий части>/**)"
    ]
  }
}
```
<!-- /FROM -->

- `acceptEdits` — правки файлов без вопроса: тесты, <!-- FROM src/frontend-permissions.md.j2, блок edits -->помощники тестов, настройки раннера<!-- /FROM edits -->, документы тестов.
  <!-- FROM src/frontend-permissions.md.j2, блок allow_build_notes -->
- `npm ci` — зависимости; `npm test`, `npx vitest`, `npx jest` — тесты и покрытие; `npm run *` — сборка и другие скрипты из
  `package.json`. Тестам — свой скрипт `test` в `package.json` (**пример:** Angular — `ng test`).
- Новая зависимость тестов (`npm install -D …`) — один раз, по разрешению человека: команды в `allow` нет.
- `frontend-coverage.py` — числа покрытия из отчёта раннера: в целом, логики, ключевых частей.
  <!-- /FROM allow_build_notes -->
- git — только чтение: история, различия, файлы коммита.
- `test-docs.py` — документы тестов: имена, переименования, «Итого» плана.
- Репозиторий на диске Windows, а работа из WSL → то же для Windows-git: `Bash(cmd.exe /c "git status*)` и т. д.
- `additionalDirectories`, `Edit`, `Write` — репозиторий части вне папки, где запущена сессия (например, подключён
  ссылкой в `project-repos/`): без них — вопрос на каждую правку там. Путь — абсолютный, оба: через ссылку и
  настоящий (`readlink -f`).

## 2. Анализ качества: mutation testing

<!-- FROM src/frontend-permissions.md.j2, блок quality_allow: строки в коде -->
```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)",
"Bash(python3 -I */tools/mutation-check.py *)", "Bash(python3 -I */tools/frontend-testmetrics.py *)"
```
<!-- /FROM -->

- Клон на каждую точку и переход на её коммит. `checkout` — только в клонах: в рабочей копии он сменил бы ветку.
  <!-- FROM src/frontend-permissions.md.j2, блок quality_notes -->
- Скрипты анализа: метрики по git; mutation testing — мутант по одному, прогон тестов, подсчёт пойманных; в клоне —
  `npm ci`.
  <!-- /FROM quality_notes -->

## 3. Без человека: ночью или в выходные

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Коммиты в рабочую ветку после <!-- FROM src/frontend-permissions.md.j2, блок commit_after -->всех тестов и сборки фронтенда<!-- /FROM commit_after -->. Push — всегда человек.
- Днём, когда человек рядом, эти два лучше не давать: коммит — точка проверки.

## 4. Запретить

```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)"
]
```

- Push, откат и удаление — только человек.
  <!-- FROM src/frontend-permissions.md.j2, блок deny_notes -->
- `.env` — секреты, AI их не читает.
  <!-- /FROM deny_notes -->

## Чего не давать

  <!-- FROM src/frontend-permissions.md.j2, блок dont_give -->
- `Bash(npx *)`, `Bash(npm install *)`, `Bash(curl *)`, `Bash(python3 *)` целиком — это любая программа, любой пакет
  или любой запрос наружу. Разрешать по одной команде, как выше.
  <!-- /FROM dont_give -->
- Доступ к трекеру и wiki на запись — только по просьбе человека.
