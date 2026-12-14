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

-> [How it was tested and all the numbers](doc/en/backend-tests-results-v1.0/README.md)

## 🚀 How to start

1. You need Python 3 - the scripts in `tools/` run on it: test documents (names, renames, "Total"), metrics,
   mutation testing. Nothing needs to be installed: only the standard library.
2. Clone this repository next to the project - it holds the rules, the test quality method, the scripts and the
   skills:

   ```text
   git clone https://github.com/konstantinTarletski/ai-test-manager.git
   ```

3. Ask AI: "write backend tests by `<path>/ai-test-manager/release/backend/backend-test-flow.md`". From there it
   goes step by step on its own; its documents - the plan, the reports, the bugs found - it creates in the project,
   where - is said in `release/documents.md`.
4. Optionally - copy the rule files into `docs/` of the project, so that the team sees them next to the code:
   `release/documents.md`, `release/terms.md` and from `release/backend/` - `backend-test-flow.md`,
   `backend-test-rules.md`.
5. Want AI to work without you, for example at night? -> [which permissions to give](release/backend/permissions.md)

How it all works, step by step - [release/backend/README.md](release/backend/README.md).

## 📁 What is where

| Folder | What is there |
|---|---|
| [src/](src/) | sources: Russian Jinja2 templates and the variables `vars.toml` - we edit only here |
| [build/](build/backend/README.md) | the compiled Russian - read it here; `FROM` marks in the text of a file - where what was taken from |
| `release/` | the English version without marks, built from `build/` at a release |
| [doc/](doc/en/backend-tests-results-v1.0/README.md) | results by version and [16 test quality criteria in plain words](doc/en/test-quality-criteria.md): `doc/ru/` and the one-to-one translation - `doc/en/` |
| [tools/](tools/) | scripts: the build (`ai-build.py`), metrics from git, mutation testing, test documents (names, renames, "Total", the order of issues) |

Inside `build/` and `release/`: `documents.md` and `terms.md` - which documents and terms are where in the project,
shared by all test kinds; `backend/` and `e2e/` - the rules, the flow and the test quality analysis method of their
kind (e2e - a draft); `skills/` - Claude Code skills.

## 🧰 Claude Code skills

Test documents - one skill per document; the flow tells the skill where the file is:
- `/tests-plan` - the work plan;
- `/tests-violations` - the violations report;
- `/tests-main` - the main test file;
- `/tests-issues` - the project issues list;
- `/tests-key-parts` - the key parts of the system and the main paths;
- `/tests-quality` - test quality.

`/ai-build` - internal, for those who maintain this repository: `compile` builds `build/` from `src/`, `release` -
the English `release/` from `build/`. It needs Python 3.11 or newer and the `jinja2` package.

Skills not installed - no problem: the flow tells AI to read the `SKILL.md` of the needed skill and follow it. To
install them - with links to the folders:

```text
for s in <path>/ai-test-manager/<build|release>/skills/*; do ln -s "$s" ~/.claude/skills/; done
```
