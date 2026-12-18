---
name: tests-main
description: The main test file of a part - create it or bring it to its form (when the rules are installed or when there is none) and keep it: current coverage, general agreements, how we write tests here, works - each with its goals ("Initial" and "Agreed"), "before -> after", links, rule differences, steps, "Next", agreements of the work, measurements. What to write where - by parameters: the main file, the plan name base and the violations report name base; the flow of the test kind gives them. Use when the rules are installed, when the flow says to update the main file (first analysis, after a plan, after a full build), or when asked to "update the main file". Invoked as /tests-main <main file> <plan base> <report base>.
---
<!-- kit 2.0-dev.4 -->

# /tests-main - main test file

Parameters - the path of the main file, the name base of the plan and of the violations report - a path without the
date (keys `MAIN`, `PLAN`, `VIOLATIONS` in `documents.md`); none - ask. When to create, update and what to measure -
by the flow of the test kind ("0. Documents -> 0.1"); here - what to write inside.

One file per part: the current state, the general agreements and the works. We do not write commits - they are in
git. The script - `python3 -I <kit>/tools/test-docs.py <command> ...`; `<kit>` - two levels above the real skill
folder (`readlink -f`).

## Create or bring to its form

- **No file** -> create it by the sections below: "Current coverage" and "How we write tests here" - "none yet",
  "Agreements" - from the flow ("1. Before you start"), in "Works" - work 1 with its own "Goals". The norms - ask the
  human again.
- **The file is there, in another form** -> bring it to the sections below. What fits a section - goes there; what
  does not fit - to the end, into the section "Other", as it is; nothing is lost. Coverage "at the start -> now",
  steps, "Next", plan, report, quality - this is a past work: its section in "Works".
- **A new work** - when the rules are installed and at step 0, if the last work is finished: its own section, on top
  of "Works"; the old ones are not erased.

## Sections - in order

- **Header** - `# <Kind> tests: main file`, the line "the current state of the tests and all agreements", links:
  terms (`TERMS`); issues found by the tests (`ISSUES`), in brackets - how many are open by criticality, from the
  table "Open"; the list changed - correct it.
- **Current coverage** - a table "Coverage | Now: `<date>`, `<commit>`": the rows - the items of the coverage
  measurement of the flow, in the same order; no goals here. Under it:
  - tests - how many, in how many files, all green or not, how many runs in a row and in what order;
  - what is counted - which code, without what, where it is set;
  - how to measure - a link to "How we write tests here";
  - dropped since the last measurement -> why.
- **Agreements** - general, for any work (**example:** a test found a bug - the code is not changed, the test pins
  how it is, the bug goes to the issues list).
- **How we write tests here** - with subheadings:
  - "Commands" - code blocks, one command per line, with the folder: run, one file, coverage and where the
    line-by-line report is, random order, build; scripts - the coverage numbers, errors one at a time; under the
    blocks - when to use which;
  - "Where and how" - where a test and its data lie, how to name it;
  - "Helpers" - each on its own line: the file and what it does;
  - "Project specifics" - what is not as usual here (**example:** labels come from the backend, time is fake).
- **Works** - the works of writing tests, the new one on top. A work may also be not by these rules (the team,
  without the flow): then "Done by" says who and how, and there are no "Goals".
- **Other** - only if something did not fit the sections when the file was brought to its form.

## A work - in order

The heading - `### <N>. <what we do>, <YYYY-MM-DD of the start>`.

- **Done by** - the files the work went by: the flow and the rules of the kind, as links, and their version - the
  release number at the top of the file, none - the commit; not by them - who and how.
- **Goals** - a table "What | Initial | Agreed": the documents folder of the part, the norms by the items of
  `RULES -> 1. Coverage`, the plan norm (3-4 h of work with AI).
  - "Initial" - written by the install: the default values of the rules.
  - "Agreed" - after the talk with the human (flow, "2. Analysis" -> 3), always; we work by it. Differs from
    "Initial" -> under the table: why, who, when.
- **Before -> after** - a table "Coverage | Started: `<date>`, `<commit>` | Finished: `<date>`, `<commit>`": the
  rows are as in "Current coverage", and the row "tests". The work goes on - "Finished" is empty.
- **Links** - the plan (the active one - `test-docs.py active <plan base>`; the work is finished - the last one), the
  violations report (`test-docs.py active <report base>`; none - "no violations" and the closed one), test quality.
- **Rule differences** - for the project, from any rules file, by the address of the item (file -> section -> item)
  and with the same numbers: "`<file> -> <section> -> 3.4` (replaces): ...", "`... -> 2.1` - removed: why",
  "`... -> 3.101` - new: ...". A new work - check them against its rules: still in force - update the address, the
  rule itself allows it now - remove.
- **Steps** - as a table: step, started, finished, done (%), what is done, tests new / changed / deleted
  (`414 / 0 / 0`, by test methods; at the bottom - "Total"); a step larger than the plan norm - "large, split into
  plans".
  - The tests of a step - the sum of the done rows of all plans with this step: `test-docs.py steps <plan base>`.
  - Work done before the plans with the "Tests" column - count once, comparing the test methods at the start commit
    and now: changed and deleted - the step of putting in order; a new one - the step of the plan row where its class
    is named; not named - the flow step for tests of its level (backend: unit - 3, integration - 4, SQL and
    schedulers - 5).
  - Done (%) - roughly: the hours of what is done against what is done plus what is left ("Next"); a finished step -
    100; no hours of what is done - roughly by the plan rows: "~60". Updated after every done plan row.
- **Next** - what is part of the steps but did not fit into the active plan: by steps, one or two lines, with hours
  (counted the same way as in the plan - skill `/tests-plan`). A plan was made or replaced -> correct "Next".
- **Agreements of the work** - only of this work (**example:** commits at night without push; what is not part of
  the work); we do not go in the order of the steps - also here.
- **Measurements** - one table, a row - a measurement: the date and all numbers of the coverage and the tests.
- **Findings about the rules** - what is wrong in the rules themselves, if it was agreed to write it down so.

## Goals - sample

The rows of the norms - the items of `RULES -> 1. Coverage`, in the same order. A backend example:

| What | Initial | Agreed |
|---|---|---|
| documents folder | [docs](../) | [docs](../) |
| unit tests overall, % | 60 | 60 |
| business logic, % | 80 | 70 |
| key parts, % in each class | 80 | 80 |
| plan norm, of work with AI | 3-4 h | 3-4 h |

Business logic: 70 instead of 80 - `<why>`; allowed by `<who>`, `<date>`.

## Form

- Short lines; something long - as a list, one item per line.
- Anything like `<...>` - in backticks: otherwise a Markdown viewer takes it for a tag and hides the text after it.
- Links - real ones, to the files and folders of the project; the document keys (`MAIN`, `ISSUES`) are not written
  into the file itself.
- The names of the sections and columns - exactly as here.
