---
name: tests-violations
description: Report on test rule violations - what to write inside: the header and a table by goal items; creating, renaming and deleting the file - by the flow of the test kind. What to write where - by parameters: the test kind and the report file; in a work the flow of the test kind gives the file, without a work - any file the human names. Use when the flow says to make a violations report (first analysis, violations appeared again) or to close it, or when asked for a "violations report", "check the tests by the rules". Invoked as /tests-violations <backend|e2e|frontend> <file> [what to do].
---
<!-- file version 2.2.0-dev.1 -->

# /tests-violations - violations report

Parameters - the test kind (`backend`, `e2e` or `frontend`) and the path of the report file; none - ask. The rules of
the kind - `<part docs>/<kind>-test-rules.md`; `<docs>` - two levels above the real skill folder (`readlink -f`),
`<part docs>` - `<docs>/<kind>/` or `<docs>` itself: where `<kind>-test-flow.md` lies.
- **In a work** - when to make a report and what goes into it, creating, renaming and deleting the file - by the
  flow of the test kind ("0. Documents -> 0.3").
- **Without a work** - the human named a file: check the tests against all items of the rules and write there; the
  coverage norms - from the rules, by default; the file exists - ask, do not overwrite.

Here - what to write inside.

## Header

The first line - `<!-- file version <number> -->`: in a work `test-docs.py new` puts it, without a work - the skill: the
number from the same line at the start of this skill.

Which step the report belongs to (**example:** `Step 0 - the first report`, `Step 3`).

## Table

By every goal item; no empty cells: a value or "-". Something needs explaining -> as text after the table,
briefly - before it.

| Goal item | Violations | Where | Reachable | Time with AI, h | Why, recommendation | Checked |
|---|---|---|---|---|---|---|
| `RULES -> 2. General -> 2.5` | 0 | - | - | 0 | - | 2026-11-20 |
| `RULES -> 3. Architecture and structure -> Test code -> 3.1` | 3 | `A`, `B`, `C` | yes | 1 | - | 2026-11-20 |
| `RULES -> 1. Coverage -> 1.1` | 50% against a norm of 60%, 1700 lines missing | `X`, `Y` - the most uncovered code | yes, without the copied libraries | 0 | 3000 lines are outside libraries; count without them | 2026-11-20 |
| `RULES -> 1. Coverage -> 1.2` | - | - | - | - | - | not checked |

- **Goal item** - by the address of headings, with the rules key: `RULES -> <section> -> <item>`.
- **Violations** - a number; `0` with a date - checked, no violations; for coverage - how much there is now against
  which norm and how much is missing.
- **Where** - links to tests (classes, files); for coverage - the classes with the most uncovered code.
- **Reachable** - whether the goal can be reached; no -> why and a recommendation: how far to lower the norm or what
  to do.
- **Time with AI, h** - "Time with AI" (`TERMS` in `documents.md`) to remove all violations of the item; count as in
  the plan (skill `/tests-plan`).
- **Checked** - the date of the check; not looked at - "not checked".
