# 🧪 AI test manager

English | [Русский](README.ru.md)

**AI writes tests on its own - by rules, not "however it turns out".**
Here are the rules for that and a way to check that the tests really got better.

> 📦 **Version 1.0 - backend tests in Java only.** E2e and frontend come in the next versions.

## 📊 What came out

On three projects:
- 📈 the tests became 1.7 to 2.1 times better - by 16 quality criteria, with mutation testing;
- 🐞 about 125 real bugs were found;
- 🤷 just asking AI to "improve the tests" would have given very little.

→ [How it was tested and all the numbers](doc/en/backend-tests-results-v1.0/README.md)

## 🚀 How to start

1. Clone this repository next to the project - it holds the rules, the test quality method, the scripts and the
   skills:

   ```text
   git clone https://github.com/konstantinTarletski/ai-test-manager.git
   ```

2. Ask AI: "write backend tests by `<path>/ai-test-manager/en/backend/backend-test-flow.md`". From there it goes step
   by step on its own; its documents - the plan, the reports, the bugs found - go into the project, where is said in
   `documents.md`.
3. Optionally copy the five rule files from `en/backend/` into `docs/` of the project, so that the team sees them next
   to the code: `terms.md`, `key-parts-flow.md`, `backend-test-flow.md`, `backend-test-rules.md`, `documents.md`.
4. Want AI to work without you, for example at night? → [which permissions to give](en/backend/permissions.md)

How it all works, step by step - [en/backend/README.md](en/backend/README.md).

## 📁 What is where

| Folder | What is there |
|---|---|
| [ru/](ru/backend/README.md) | the source text, in Russian |
| [en/](en/backend/README.md) | the English version, built from `ru/` at a release |
| [tools/](tools/) | test quality scripts: metrics from git, mutation testing |

Inside a language: `backend/` - the rules and the results, `quality/` - how to analyse test quality, `skills/` -
Claude Code skills.

## 🧰 Claude Code skills

- `/tests-quality backend` - score the test quality of a project.
- `/tests-release` - internal, for those who maintain this repository: builds the English release, `en/` from `ru/`.

Install with a link to the folder:

```text
ln -s <path>/ai-test-manager/<ru|en>/skills/tests-quality ~/.claude/skills/tests-quality
ln -s <path>/ai-test-manager/ru/skills/tests-release ~/.claude/skills/tests-release
```
