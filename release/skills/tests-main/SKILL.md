---
name: tests-main
description: The main test file of a part - where we are now: coverage, links to the active plan and violations report, steps, "Next", rule differences, agreements, coverage history. What to write where - by parameters: the main file, the plan name base and the violations report name base; the flow of the test kind gives them. Use when the flow says to update the main file (first analysis, after a plan, after a full build), or when asked to "update the main file". Invoked as /tests-main <main file> <plan base> <report base>.
---

# /tests-main - main test file

Parameters - the path of the main file, the name base of the plan and of the violations report - a path without the
date (keys `MAIN`, `PLAN`, `VIOLATIONS` in `documents.md`); none - ask. When to create, update and what to measure -
by the flow of the test kind ("0. Documents -> 0.1"); here - what to write inside.

The current state and all general agreements, one file per part. We do not write commits - they are in git.
The script - `python3 -I <root>/tools/test-docs.py <command> ...`; the root - three levels above the real skill
folder (`readlink -f`): the ai-test-manager repository or the project the kit is copied into.

## Sections - in order

- **Coverage** - the measurement date in bold, a table under it (sample below); dropped since the last measurement ->
  why, as text under the table.
- **Links** - to the active plan (`test-docs.py active <plan base>`) and to the active violations report
  (`test-docs.py active <report base>`; there is none - "No violations"); to the line-by-line coverage reports - where
  they are, of which date and with which command to make them.
- **Steps** - as a table: step, started, finished, done (%), what is done, tests new / changed / deleted
  (`414 / 0 / 0`, by test methods; at the bottom - "Total"); a step larger than the plan norm - "large, split into
  plans".
  - The tests of a step - the sum of the done rows of all plans with this step: `test-docs.py steps <plan base>`.
  - The work before the plans with the "Tests" column - count once, by comparing the test methods at the start commit
    and now: changed and deleted - the step of putting things in order; a new one - the step of the plan row that
    names its class; not named - the flow step for tests of its level (backend: unit - 3, integration - 4, SQL and
    scheduled jobs - 5).
  - Done (%) - rough: the hours of what is done against what is done plus what is left ("Next"); a finished step -
    100; no hours of what is done - rough by plan rows: "~60". Updated after every done plan row.
- **Next** - what belongs to the steps but did not fit into the active plan: by step, in one or two lines, with hours
  (count the same way as in the plan - skill `/tests-plan`). A plan is made or replaced -> correct "Next".
- **Rule differences** - for the project, from any rule file, by the address of the item (file -> section -> item)
  and with the same numbers: "`<file> -> <section> -> 3.4` (replaces): ...", "`... -> 2.1` - dropped: why",
  "`... -> 3.101` - new: ...".
- **Agreements** - general ones; we go out of step order - here too.
- **Plan norm** - 3-4 h of work with AI, unless agreed otherwise.
- **How we write tests here.**
- **Coverage history** - one table, a row per measurement: the date and all coverage numbers.

## Coverage - sample

Rows - the coverage measurement items from the flow, in the same order. A backend example:

**2026-11-27**

| Coverage | At the start | Now | Goal | Reason |
|---|---|---|---|---|
| unit tests overall | 41% | 55% | 60% | - |
| unit tests of business logic | 48% | 66% | 70% | lowered from 80%: <why>; allowed by <who>, <date> |
| unit tests of key parts | 52% | 78% | 80% | - |
| integration tests overall | 30% | 44% | - | no norm |
| integration tests of key parts | 35% | 61% | - | no norm |
| all tests together | 58% | 70% | - | no norm |

- **At the start** - the measurement of the first analysis.
- **Goal** - the norm from the rules; lowered -> the new one, and in "Reason" - why, who allowed it and when.
