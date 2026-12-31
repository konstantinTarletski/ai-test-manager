<!-- file version 2.2.0-dev.1 -->
# 📁 Структура в проекте: что где

[English](../en/PROJECT-STRUCTURE.md) | Русский

Где лежат файлы кита и документы тестов в проекте после установки. Раскладка — одна на весь проект, выбирают при
установке:
- **по папкам** — каждый вид тестов в своей папке; для нескольких видов;
- **плоско** — всё прямо в папке документов; для одного вида, когда документы тестов — в репозитории этой части
  (**пример:** только бэкенд).

К плоской добавляют вид → установка предложит разложить по папкам: перенесёт документы сама и поправит ссылки.

Папка документов — по умолчанию `docs/`, другую называют при установке. Где какой документ в этом проекте — в его
`docs/documents.md`.

## По папкам

**Пример** — бэкенд и фронтенд:
```text
 проект/
 ├── .claude/skills/tests-*        ссылки на docs/skills/tests-* — чтобы Claude Code нашёл скиллы
 └── docs/
     ├── documents.md               где какие документы тестов            ┐
     ├── terms.md                   термины                               │
     ├── test-quality-criteria.md   16 признаков качества                 │ файлы кита — общие
     ├── skills/tests-*/            скиллы                                │
     ├── tools/                     скрипты                               ┘
     │
     ├── key-parts.md               ключевые части всей системы           ┐ ведёт AI — общие
     ├── project-issues-common.md   проблемы сразу нескольких частей      ┘
     │
     ├── backend/
     │   ├── backend-test-flow.md              порядок работы             ┐
     │   ├── backend-test-rules.md             какими должны быть тесты   │ файлы кита — вида
     │   ├── backend-test-quality-method.md    как мерить качество        │
     │   ├── backend-permissions.md            разрешения Claude Code     ┘
     │   │
     │   ├── backend-testing.md                главный файл               ┐
     │   ├── project-issues-backend.md         проблемы, которые нашли    │
     │   ├── backend-testing-quality-2026-12-22.md   качество: замер      │ ведёт AI — вида
     │   └── backend-work-1-2026-12-22/        папка работы               │
     │       ├── plan-2026-12-22.md            план                       │
     │       └── violations-2026-12-22.md      отчёт по нарушениям        ┘
     │
     └── frontend/                             то же для фронтенда
```

## Плоско

**Пример** — только бэкенд:
```text
 проект/
 ├── .claude/skills/tests-*        ссылки на docs/skills/tests-*
 └── docs/
     ├── documents.md, terms.md, test-quality-criteria.md, skills/, tools/       файлы кита — общие
     ├── backend-test-flow.md, backend-test-rules.md,                            файлы кита — вида
     │   backend-test-quality-method.md, backend-permissions.md
     ├── key-parts.md, project-issues-common.md                                  ведёт AI — общие
     ├── backend-testing.md                    главный файл                      ┐
     ├── project-issues-backend.md             проблемы, которые нашли тесты     │
     ├── backend-testing-quality-2026-12-22.md качество: замер                   │ ведёт AI — вида
     └── backend-work-1-2026-12-22/            папка работы                      │
         ├── plan-2026-12-22.md                план                              │
         └── violations-2026-12-22.md          отчёт по нарушениям               ┘
```

Те же файлы, только без папки вида: flow — `docs/backend-test-flow.md`, а не `docs/backend/backend-test-flow.md`.

Что в каждом документе и когда он появляется — [DESCRIBE_FLOW.md → Документы](DESCRIBE_FLOW.md#документы).
