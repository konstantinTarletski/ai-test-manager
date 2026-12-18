<!-- BUILD из src/tests-settings.md.j2. Правим в src/, собираем tools/ai-build.py compile. -->
# Настройки кита тестов

Пропуски кита в этом проекте: папки документов и нормы покрытия. Ставятся при установке кита — сразу во все файлы
кита; человек не указал — значение по умолчанию. Поменять — значение здесь, потом снова установить кит; в других
файлах кита не править.

| Ключ | Значение | По умолчанию | Что это |
|---|---|---|---|
| `docs` | <!-- SET: docs -->docs<!-- /SET --> | <!-- FROM vars.toml: docs_folder -->docs<!-- /FROM --> | `<docs>` — папка документов проекта, в ней же файлы кита; одна папка в корне проекта |
| `docs.backend` | <!-- SET: docs.backend -->docs<!-- /SET --> | <!-- FROM vars.toml: kinds.backend.docs_folder -->docs<!-- /FROM --> | `<docs части>` бэкенда, путь от корня проекта |
| `docs.frontend` | <!-- SET: docs.frontend -->docs<!-- /SET --> | <!-- FROM vars.toml: kinds.frontend.docs_folder -->docs<!-- /FROM --> | `<docs части>` фронтенда, путь от корня проекта |
| `docs.e2e` | <!-- SET: docs.e2e -->docs<!-- /SET --> | <!-- FROM vars.toml: kinds.e2e.docs_folder -->docs<!-- /FROM --> | `<docs части>` e2e, путь от корня проекта |
| `backend.norm.unit` | <!-- SET: backend.norm.unit -->60<!-- /SET --> | <!-- FROM vars.toml: kinds.backend.norm.unit -->60<!-- /FROM --> | покрытие юнит-тестами в целом, % (`RULES[backend] → 1. Покрытие → 1.1`) |
| `backend.norm.business` | <!-- SET: backend.norm.business -->80<!-- /SET --> | <!-- FROM vars.toml: kinds.backend.norm.business -->80<!-- /FROM --> | покрытие бизнес-логики, % (`RULES[backend] → 1. Покрытие → 1.2`) |
| `backend.norm.key-parts` | <!-- SET: backend.norm.key-parts -->80<!-- /SET --> | <!-- FROM vars.toml: kinds.backend.norm.key_parts -->80<!-- /FROM --> | покрытие ключевых частей, % (`RULES[backend] → 1. Покрытие → 1.3`) |
| `frontend.norm.unit` | <!-- SET: frontend.norm.unit -->60<!-- /SET --> | <!-- FROM vars.toml: kinds.frontend.norm.unit -->60<!-- /FROM --> | покрытие фронтенда в целом, % (`RULES[frontend] → 1. Покрытие → 1.1`) |
| `frontend.norm.logic` | <!-- SET: frontend.norm.logic -->80<!-- /SET --> | <!-- FROM vars.toml: kinds.frontend.norm.logic -->80<!-- /FROM --> | покрытие логики фронтенда, % (`RULES[frontend] → 1. Покрытие → 1.2`) |
| `frontend.norm.key-parts` | <!-- SET: frontend.norm.key-parts -->80<!-- /SET --> | <!-- FROM vars.toml: kinds.frontend.norm.key_parts -->80<!-- /FROM --> | покрытие ключевых частей фронтенда, % (`RULES[frontend] → 1. Покрытие → 1.3`) |
| `frontend.norm.components` | <!-- SET: frontend.norm.components -->100<!-- /SET --> | <!-- FROM vars.toml: kinds.frontend.norm.components -->100<!-- /FROM --> | компоненты с логикой, у которых есть тест, % (`RULES[frontend] → 1. Покрытие → 1.6`) |
