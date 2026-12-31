<!-- file version 2.2.0-dev.1 -->
# 📁 Структура репозитория кита: что где

[English](../en/KIT-STRUCTURE.md) | Русский

Только где какие папки и файлы лежат.

| Папка, файл | Что там |
|---|---|
| [**`release/`**](../../release/) | **готовый кит** — ставится в проект; наверху общее для всех видов: `documents.md`, `terms.md`, `test-quality-criteria.md`, `skills/`, `tools/` |
| [**`release/backend/`**](../../release/backend/) | Java-тесты: правила, flow, метод качества, разрешения |
| [**`release/frontend/`**](../../release/frontend/) | фронтенд-тесты — то же |
| [**`release/e2e/`**](../../release/e2e/) | e2e-тесты — то же |
| [`src/`](../../src/) | исходники правил на русском — правим только здесь |
| [`build/`](../../build/) | собранные правила на русском — читаем и проверяем |
| [`tools/`](../../tools/) | скрипты: сборка, установка, метрики тестов |
| [`.claude/skills/`](../../.claude/skills/) | скиллы самого кита: `ai-build` — сборка и выпуск, `tests-install` — установка в проект |
| [`.claude-plugin/`](../../.claude-plugin/) | описание плагина Claude Code: кит можно поставить и [плагином](HOW-TO-RUN-KIT.md#1-поставить-кит) |
| [`doc/ru/`](./), [`doc/en/`](../en/) | документация на русском и на английском |
| [`VERSION`](../../VERSION) | номер выпуска |

## Подробнее, по файлам

**Пример:**
```text
 ai-test-manager/
 ├── README.ru.md                   главная страница; README.md — её английский перевод
 ├── VERSION                        номер выпуска (например, 2.1.0)
 ├── ruff.toml                      настройки Ruff: проверка скриптов tools/
 │
 ├── src/                           исходники правил на русском — правим только здесь
 │   ├── vars.toml                  значения: нормы покрытия, пути документов, что в какой вид идёт
 │   ├── _test-flow.md.j2           общий flow — один на все виды, с блоками
 │   ├── _test-quality.md.j2        общий метод качества
 │   ├── _permissions.md.j2         общие разрешения Claude Code и работа без человека
 │   ├── backend-test-flow.md.j2    flow бэкенда — только его блоки
 │   ├── backend-test-rules.md.j2   правила бэкенда
 │   ├── backend-…                  метод качества, разрешения; то же у frontend-… и e2e-…
 │   ├── documents.md.j2            где какие документы в проекте
 │   ├── terms.md                   термины
 │   ├── test-quality-criteria.md   16 признаков качества
 │   └── skills/<скилл>/SKILL.md    скиллы: tests-* — для проектов, ai-build и tests-install — самого кита
 │
 ├── build/                         собранные правила на русском — читаем и проверяем, руками не правим
 │   ├── backend-test-flow.md …     все файлы в одной папке, с пометками, откуда пришёл кусок текста
 │   ├── skills/
 │   └── hashes.json                с какого русского текста переведён каждый английский файл
 │
 ├── release/                       готовый кит на английском — ставится в проект как есть
 │   ├── documents.md, terms.md, test-quality-criteria.md
 │   ├── skills/tests-*/            скиллы для проектов
 │   ├── tools/                     скрипты для проектов — копии из tools/, руками не правим
 │   ├── backend/                   backend-test-flow.md, -test-rules.md, -test-quality-method.md, -permissions.md
 │   ├── frontend/                  то же для фронтенда
 │   └── e2e/                       то же для e2e
 │
 ├── tools/                         скрипты — правим здесь
 │   ├── ai-build.py                сборка и выпуск — только для кита
 │   ├── tests-install.py           установка в проект — только для кита
 │   ├── test-docs.py               документы тестов: имена, переименования, «Итого» — в проекты
 │   ├── mutation-check.py          ошибки в копии кода: ловят ли их тесты — в проекты
 │   ├── testmetrics.py             метрики Java-тестов — в проекты с бэкендом
 │   └── frontend-coverage.py, frontend-testmetrics.py   покрытие и метрики — в проекты с фронтендом
 │
 ├── .claude/skills/                английские скиллы самого кита: ai-build, tests-install
 ├── .claude-plugin/                plugin.json, marketplace.json — кит как плагин Claude Code
 │
 └── doc/
     ├── ru/                        документация на русском — пишем здесь
     │   ├── HOW-TO-RUN-KIT.md      как поставить и запустить
     │   ├── DESCRIBE_FLOW.md       что делает кит и какие документы ведёт
     │   ├── KEY-PARTS.md           ключевые части системы: как AI их находит
     │   ├── VIOLATIONS.md          нарушения правил: как AI их находит
     │   ├── QUALITY.md             как меряем качество тестов
     │   ├── BUILD.md               как собирается кит
     │   ├── KIT-STRUCTURE.md       этот файл
     │   ├── PROJECT-STRUCTURE.md   что где в проекте: по папкам и плоско
     │   ├── HISTORY.md             как появился кит
     │   ├── tests-results.md       все отчёты одной таблицей
     │   └── <вид>-tests-results-v<версия>/   отчёт: как проверяли и что получилось
     └── en/                        английский перевод doc/ru/
```

Как кит ляжет в проект — [PROJECT-STRUCTURE.md](PROJECT-STRUCTURE.md).
