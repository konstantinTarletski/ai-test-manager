<!-- file version 2.2.0-dev.1 -->
# 📁 Structure of the kit repository: what is where

English | [Русский](../ru/KIT-STRUCTURE.md)

Only where which folders and files are.

| Folder, file | What is there |
|---|---|
| [**`release/`**](../../release/) | **the finished kit** - it is installed into a project; at the top the common part for all kinds: `documents.md`, `terms.md`, `test-quality-criteria.md`, `skills/`, `tools/` |
| [**`release/backend/`**](../../release/backend/) | Java tests: rules, flow, quality method, permissions |
| [**`release/frontend/`**](../../release/frontend/) | frontend tests - the same |
| [**`release/e2e/`**](../../release/e2e/) | e2e tests - the same |
| [`src/`](../../src/) | the sources of the rules in Russian - we edit only here |
| [`build/`](../../build/) | the compiled rules in Russian - we read and check them |
| [`tools/`](../../tools/) | scripts: build, install, test metrics |
| [`.claude/skills/`](../../.claude/skills/) | the kit's own skills: `ai-build` - build and release, `tests-install` - install into a project |
| [`.claude-plugin/`](../../.claude-plugin/) | the description of the Claude Code plugin: the kit can be installed [as a plugin](HOW-TO-RUN-KIT.md#1-install-the-kit) too |
| [`doc/ru/`](../ru/), [`doc/en/`](./) | documentation in Russian and in English |
| [`VERSION`](../../VERSION) | the release number |

## In more detail, by files

**Example:**
```text
 ai-test-manager/
 ├── README.ru.md                   the main page; README.md - its English translation
 ├── VERSION                        the release number (for example, 2.1.0)
 ├── ruff.toml                      the settings of Ruff: the check of the scripts in tools/
 │
 ├── src/                           the sources of the rules in Russian - we edit only here
 │   ├── vars.toml                  values: coverage norms, document paths, what goes into which kind
 │   ├── _test-flow.md.j2           the common flow - one for all kinds, with blocks
 │   ├── _test-quality.md.j2        the common quality method
 │   ├── _permissions.md.j2         the common Claude Code permissions and working without the human
 │   ├── backend-test-flow.md.j2    the backend flow - only its blocks
 │   ├── backend-test-rules.md.j2   the backend rules
 │   ├── backend-...                the quality method, permissions; the same for frontend-... and e2e-...
 │   ├── documents.md.j2            where each document is in the project
 │   ├── terms.md                   terms
 │   ├── test-quality-criteria.md   16 quality criteria
 │   └── skills/<skill>/SKILL.md    skills: tests-* - for projects, ai-build and tests-install - the kit's own
 │
 ├── build/                         the compiled rules in Russian - we read and check them, not edited by hand
 │   ├── backend-test-flow.md ...   all files in one folder, with marks where a piece of text came from
 │   ├── skills/
 │   └── hashes.json                which Russian text each English file was translated from
 │
 ├── release/                       the finished kit in English - installed into a project as it is
 │   ├── documents.md, terms.md, test-quality-criteria.md
 │   ├── skills/tests-*/            skills for projects
 │   ├── tools/                     scripts for projects - copies from tools/, not edited by hand
 │   ├── backend/                   backend-test-flow.md, -test-rules.md, -test-quality-method.md, -permissions.md
 │   ├── frontend/                  the same for the frontend
 │   └── e2e/                       the same for e2e
 │
 ├── tools/                         scripts - we edit them here
 │   ├── ai-build.py                build and release - only for the kit
 │   ├── tests-install.py           install into a project - only for the kit
 │   ├── test-docs.py               test documents: names, renames, "Total" - into projects
 │   ├── mutation-check.py          errors in a copy of the code: do the tests catch them - into projects
 │   ├── testmetrics.py             metrics of Java tests - into projects with a backend
 │   └── frontend-coverage.py, frontend-testmetrics.py   coverage and metrics - into projects with a frontend
 │
 ├── .claude/skills/                the kit's own skills in English: ai-build, tests-install
 ├── .claude-plugin/                plugin.json, marketplace.json - the kit as a Claude Code plugin
 │
 └── doc/
     ├── ru/                        documentation in Russian - we write here
     │   ├── HOW-TO-RUN-KIT.md      how to install and run it
     │   ├── DESCRIBE_FLOW.md       what the kit does and which documents it keeps
     │   ├── KEY-PARTS.md           key parts of the system: how AI finds them
     │   ├── VIOLATIONS.md          rule violations: how AI finds them
     │   ├── QUALITY.md             how we measure test quality
     │   ├── BUILD.md               how the kit is built
     │   ├── KIT-STRUCTURE.md       this file
     │   ├── PROJECT-STRUCTURE.md   what is where in a project: by folders and flat
     │   ├── HISTORY.md             how the kit appeared
     │   ├── tests-results.md       all reports in one table
     │   └── <kind>-tests-results-v<version>/   a report: how it was tested and what came out
     └── en/                        the English translation of doc/ru/
```

How the kit is laid out in a project - [PROJECT-STRUCTURE.md](PROJECT-STRUCTURE.md).
