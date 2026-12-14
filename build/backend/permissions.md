<!-- BUILD из src/backend/permissions.md.j2. Правим в src/, собираем tools/ai-build.py compile. -->
# 🔐 Разрешения: чтобы работало без вопросов

Без разрешений Claude Code спрашивает на каждую команду, и работа по шагам стоит, пока человек не ответит. Ниже —
что разрешить, чтобы AI работал сам, и что запретить.

⚠️ Собрано по тому, что разрешали на трёх проектах; целиком этот набор ещё не проверяли.

Куда: `.claude/settings.json` проекта (общие, в git) или `.claude/settings.local.json` (свои, не в git). Разрешения —
в `permissions.allow`, запреты — в `permissions.deny`; запрет сильнее разрешения.

## 1. Основное: AI пишет тесты, человек коммитит

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "allow": [
      "Bash(./gradlew *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(docker ps*)", "Bash(docker images*)",
      "Bash(python3 -I */tools/test-docs.py *)"
    ]
  }
}
```

- `acceptEdits` — правки файлов без вопроса: тесты, тестовые данные, документы тестов.
- `./gradlew *` — сборка, тесты, покрытие; полная сборка перед коммитом — тоже.
- git — только чтение: история, различия, файлы коммита.
- `docker ps`, `docker images` — проверить, что Docker для интеграционных тестов жив.
- `test-docs.py` — документы тестов: имена, переименования, «Итого» плана.
- Репозиторий на диске Windows, а работа из WSL → то же для Windows-git: `Bash(cmd.exe /c "git status*)` и т. д.

## 2. Анализ качества: mutation testing

```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)",
"Bash(python3 -I */tools/mutation-check.py *)", "Bash(python3 -I */tools/testmetrics.py *)"
```

- Клон на каждую точку и переход на её коммит. `checkout` — только в клонах: в рабочей копии он сменил бы ветку.
- Скрипты анализа: метрики по git и mutation testing.

## 3. Без человека: ночью или в выходные

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Коммиты в рабочую ветку после полной сборки — так шёл третий проект. Push — всегда человек.
- Днём, когда человек рядом, эти два лучше не давать: коммит — точка проверки.

## 4. Запретить

```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)"
]
```

- Push, откат и удаление — только человек.
- `.env` — секреты, AI их не читает.

## Чего не давать

- `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` целиком — это любой запрос наружу или любая программа.
  Разрешать по одному скрипту, как в разделе 2.
- Доступ к трекеру и wiki на запись — только по просьбе человека.
