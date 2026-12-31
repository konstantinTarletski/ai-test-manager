<!-- file version 2.2.0-dev.1 -->
# Document rules

Documents and folders of the project the rules are applied to: key, path, what is in it. In the rules, flows and
skills we name them by the key; the path - only here.

- `<docs>` - the folder of the project's test documents: the common rule files, the skills and scripts, the common
  documents. In this project it is set by the install: <!-- SET: docs -->docs<!-- /SET -->.
- `<part docs>` - the folder of a part: the rule files of that kind and the documents of that part. The layout is
  chosen at the install:
  - by folders - `<docs>/<kind>/`;
  - flat - `<docs>` itself, everything in one folder (**example:** the test documents are in the backend
    repository).

  Which one the project has - by where `<kind>-test-flow.md` lies.
- The human may override any key - give the document their own path; then we take it everywhere, and write that path
  into the main file (`MAIN`).
- A key - only where the human may want their own path; where it is always "as in the project" - we write it in
  words, without a key.
- `<kind>` - `backend`, `frontend` or `e2e`: the part of the system and the kind of its tests.
- A key is about the document of the kind the text is about: in the backend flow `MAIN` is the main file of the
  backend. Of another kind - the kind in brackets: `ISSUES[frontend]`.
- `<KEY>` - the path of the document, for example in a skill parameter: `/tests-issues <ISSUES> <ISSUES-COMMON>`. For
  a document with a date - the path without `-<YYYY-MM-DD>.md`.
- `<WORK>` in paths - the real work folder: the active one - `test-docs.py work-active <part docs> <kind>`.

## 1. Where things are

### 1.1 General

| Key | File | What is in it |
|---|---|---|
| `TERMS` | `<docs>/terms.md` | project rules: terms |
| `KEY-PARTS` | `<docs>/key-parts.md` | key parts of the system and main paths (skill `/tests-key-parts`) |
| `ISSUES-COMMON` | `<docs>/project-issues-common.md` | issues of the documentation itself and of several parts at once (two or all three); at the top - links to the issue files of the parts; always exists, no issues - "None found, checked <YYYY-MM-DD>" |
| `ISSUES` | `<part docs>/project-issues-<kind>.md` | issues of the part: by criticality, with the risk and the hours to fix (skill `/tests-issues`); the line `Tests:` - the test that pins the issue; tests to delete; always exists, no issues - "None found, checked <YYYY-MM-DD>" |
| `AUDIT` | `<docs>/project-audits/audit-report-<YYYY-MM-DD>.md` | project audit |

### 1.2 Tests

When to do what - `FLOW`, how to keep a document - the skill.

| Key | File | What is in it |
|---|---|---|
| `FLOW` | `<part docs>/<kind>-test-flow.md` | project rules: how to reach the goal |
| `RULES` | `<part docs>/<kind>-test-rules.md` | project rules: the goal - what the tests should be like |
| `MAIN` | `<part docs>/<kind>-testing.md` | main file: the current state and the works (skill `/tests-work`) |
| `WORK` | `<part docs>/<kind>-work-<N>-<YYYY-MM-DD>/` | work folder - its plans and violations reports; `<N>` - the number of the work of the kind, the date - of its start; creation and names - `FLOW -> 0.2` |
| `PLAN` | `<WORK>/plan-<YYYY-MM-DD>.md` | work plan (skill `/tests-plan`); creation and names - `FLOW -> 0.7` |
| `VIOLATIONS` | `<WORK>/violations-<YYYY-MM-DD>.md` | violations report (skill `/tests-violations`); creation and names - `FLOW -> 0.3` |
| `QUALITY` | `<part docs>/<kind>-testing-quality-<YYYY-MM-DD>.md` | test quality, a file per measurement: at the start of a work, at its end and separately, when asked (skill `/tests-quality`) |

### 1.3 Repositories and folders

| Key | By default | What is in it |
|---|---|---|
| `REPO` | the repository of the part; none - the human creates it | code of the backend or the frontend, e2e tests; it may also be one repository for everything |
| `STAND` | `<REPO[e2e]>/stand/` | own e2e environment: everything that brings it up |
| `SEED` | in `REPO[backend]`, where the backend keeps the test data of the migrations; not found - ask | test data of the project (seed): the backend keeps it, it is applied together with the migrations |
| - | `<docs>/tools/` | the test scripts, common and of one kind: installed with the rules; AI fits them to the project (`FLOW -> 0. Documents`) |
| - | `<docs>/skills/` | the test skills: installed with the rules; Claude Code sees them through the links `.claude/skills/<skill>` -> `<docs>/skills/<skill>`, the install sets them; no links - we read `SKILL.md` ourselves |
