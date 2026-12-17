---
name: tests-violations
description: Report on test rule violations - what to write inside: the header and a table by goal items; creating, renaming and deleting the file - by the flow of the test kind. What to write where - by a parameter: the report name base (the path of the VIOLATIONS key in documents.md without the date), the flow of the test kind gives it. Use when the flow says to make a violations report (first analysis, violations appeared again) or to close it, or when asked for a "violations report". Invoked as /tests-violations <name base> [what to do].
---
<!-- kit 2.0-dev.2 -->

# /tests-violations - violations report

Parameter - the report name base: a path without the date (key `VIOLATIONS` in `documents.md`); none - ask.
When to make a report and what goes into it - by the flow of the test kind; creating, renaming and deleting the
file - also by the flow ("0. Documents -> 0.2"); here - what to write inside.

## Header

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
- **Time with AI, h** - pure coding, how many hours it takes to remove all violations of the item; count the same way
  as in the plan (skill `/tests-plan`, the "Time with AI" column).
- **Checked** - the date of the check; not looked at - "not checked".
