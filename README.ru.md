# 🧪 AI test manager

[English](README.md) | Русский

**AI пишет тесты сам — по правилам, а не «как получится».**
Здесь правила для этого и способ проверить, что тесты на самом деле стали лучше.

> 📦 **Версия 1.0 — только бэкенд-тесты на Java.** E2e и фронтенд — в следующих версиях.

## 📊 Что получилось

На трёх проектах:
- 📈 тесты стали в 1,7–2,1 раза лучше — по 16 признакам качества, с mutation testing;
- 🐞 нашли около 125 настоящих багов;
- 🤷 просто попросить AI «улучши тесты» дало бы совсем немного.

→ [Как проверяли и все цифры](ru/backend/results/README.md)

## 🚀 Как начать

1. Склонируйте этот репозиторий рядом с проектом — в нём правила, метод анализа качества, скрипты и скиллы:

   ```text
   git clone https://github.com/konstantinTarletski/ai-test-manager.git
   ```

2. Попросите AI: «пиши бэкенд-тесты по `<путь>/ai-test-manager/en/backend/backend-test-flow.md`». Дальше он идёт по
   шагам сам; свои документы — план, отчёты, найденные баги — заводит в проекте, где — сказано в `documents.md`.
3. По желанию — скопируйте пять файлов правил из `en/backend/` в `docs/` проекта, чтобы команда видела их рядом с
   кодом: `terms.md`, `key-parts-flow.md`, `backend-test-flow.md`, `backend-test-rules.md`, `documents.md`.
4. Хотите, чтобы AI работал без вас, например ночью? → [какие разрешения дать](ru/backend/permissions.md)

Как это всё устроено, по шагам — [ru/backend/README.md](ru/backend/README.md).

## 📁 Что где

| Папка | Что там |
|---|---|
| [ru/](ru/backend/README.md) | исходный текст, на русском |
| [en/](en/backend/README.md) | английская версия, собирается из `ru/` на релизе |
| [tools/](tools/) | скрипты анализа качества: метрики по git, mutation testing |

Внутри языка: `backend/` — правила и результаты, `quality/` — как анализировать качество тестов, `skills/` — скиллы
Claude Code.

## 🧰 Скиллы Claude Code

- `/tests-quality backend` — оценить качество тестов проекта.
- `/tests-release` — внутренний, для тех, кто ведёт этот репозиторий: собирает релиз на английском, `en/` из `ru/`.

Подключаются ссылкой на папку:

```text
ln -s <путь>/ai-test-manager/<ru|en>/skills/tests-quality ~/.claude/skills/tests-quality
ln -s <путь>/ai-test-manager/ru/skills/tests-release ~/.claude/skills/tests-release
```
