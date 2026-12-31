---
name: tests-work
description: A test work of a kind and the main file - start a new work (the last one is not finished - warn: it becomes invalid), create the main file or bring it to the sample, the sample of the main file for every update: current coverage, general agreements, how we write tests here, works - each with its folder, goals ("Initial" and "Agreed"), "before -> after", links, rule differences, steps, "Next", agreements of the work, measurements. The paths - from documents.md next to the skill. Use when asked for "a new work", "start again with other goals", "update the main file", when the rules are installed and when the flow says to start a work or update the main file. Invoked as /tests-work [<backend|e2e|frontend>] [what to do].
---
<!-- file version 2.2.0-dev.1 -->

# /tests-work - test work and the main file

Parameters - the test kind and what to do:
- "new work" - by default;
- "create" - only the main file, without a new work: none - create it, not as in the sample - bring it to the sample
  (the install calls it so);
- "update" - the main file during the work (the flow calls it so).

No kind: one kind is installed in the project - that one; several - ask.

`<docs>` - two levels above the real skill folder (`readlink -f`); the paths - from `<docs>/documents.md`: the main
file - `MAIN`, the work folder - `WORK`; `<part docs>` - `<docs>/<kind>/` or `<docs>` itself: where
`<kind>-test-flow.md` lies. When to update and what to measure - by the flow of the test kind ("0. Documents ->
0.1", the work - "0.2").
The script - `python3 -I <docs>/tools/test-docs.py <command> ...` (below - `test-docs.py`).

**Scripts** - not a ready tool but an idea: they show what we want to get. We tried to make them work at once, but before
the first run in a project AI reads the script and fits it to the project: paths, names, the build. What it fixed - a
line in the main file. `WARNING`, `ERROR`, `NOT MEASURED` in the output or an exit code that is not 0 -> we do not trust
the result: AI finds the cause, fixes it and runs again.

One main file per kind: the current state, the general agreements and the works. Commits are not written - they are
in git. Works of different kinds do not get in each other's way: a new backend work does not interrupt the frontend
work.

## New work

1. No main file - create it, not as in the sample - bring it to the sample (below, "Create the main file").
2. An active work exists (`test-docs.py work-active <part docs> <kind>`) -> warn and wait for "yes".

   **Example:**
   ```text
   Work 1 (started 2026-12-17) is not finished: 3 steps of 7 are done.
   A new work makes it invalid: its folder gets the ending -invalid,
   the main file gets a note and the measurement of today. Start?
   ```

   "Yes" ->
   - the coverage measurement of today - into "Finished" of its "Before -> after" and into "Measurements"; the code
     has not changed since the last measurement - the last measurement;
   - the heading - with `- invalid` at the end, the first line - "Invalid since `<date>`: work `<N>` started";
   - the active plan and violations report in its folder -
     `test-docs.py close <file> --as=invalid --note='Work interrupted <YYYY-MM-DD>' --links=<part docs>`;
   - the folder - `test-docs.py close <folder> --as=invalid --links=<part docs>`.

   "No" - change nothing.
3. The folder - `test-docs.py work-new <part docs> <kind>`.
4. The section of the work - on top of "Works" (below, "A work - in order"): "Initial" - the norms of
   `RULES -> 1. Coverage`; ask the human, "Agreed" - as "Initial" or their own, the answer -> "Agreed". The flow calls
   it ("1. Before you start") - this question goes into its common list of questions.
5. The human called it - ask in the human's language: "Shall I start the flow now?". "Yes" - go on in this session
   by `<part docs>/<kind>-test-flow.md` (the real path); "no" - say where to start later: a new session "Write the
   tests by `<part docs>/<kind>-test-flow.md`".

## Create the main file

By the sections below: "Current coverage" and "How we write tests here" - "none yet", "Agreements" - from the flow
("1. Before you start"), "Works" - "none yet". The file exists, but not as in the sample - bring it to the sample.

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
- **Agreements** - general, for any work. The first line - always: "A test found a bug - may the code be changed:
  **not at all**" (the default) or the permission - who, when, what may change. Then - the others (**example:**
  new packages for the tests - allowed).
- **How we write tests here** - with subheadings:
  - "Commands" - code blocks, one command per line, with the folder: run, one file, coverage and where the
    line-by-line report is, random order, build; scripts - the coverage numbers, errors one at a time; under the
    blocks - when to use which;
  - "Where and how" - where a test and its data lie, how to name it;
  - "Helpers" - each on its own line: the file and what it does;
  - "Project specifics" - what is not as usual here (**example:** labels come from the backend, time is fake).
- **Works** - the works of writing tests, the new one on top; the numbers do not repeat.

## A work - in order

The heading - `### <N>. <what we do>, <YYYY-MM-DD of the start>`; interrupted - `- invalid` at the end.

- **Invalid** - only for an interrupted one, the first line: "Invalid since `<date>`: work `<N>` started".
- **Folder** - a link to the work folder: its plans and violations reports.
- **Done by** - the files the work went by: the flow and the rules of the kind, as links, and their version - "file
  version `<number>`", the number - at the start of the file.
- **Goals** - a table "What | Initial | Agreed": the norms by the items of `RULES -> 1. Coverage`, the plan norm
  (3-4 h of work with AI).
  - "Initial" - the default values of the rules, written by the skill for a new work.
  - "Agreed" - after the talk with the human (a new work, flow "2. Analysis" -> 3), always; we work by it. Differs
    from "Initial" -> under the table: why, who, when.
- **Before -> after** - a table "Coverage | Started: `<date>`, `<commit>` | Finished: `<date>`, `<commit>`": the
  rows are as in "Current coverage", and the row "tests". The work goes on - "Finished" is empty.
- **Links** - the plan (the active one - `test-docs.py active <folder>/plan`; the work is finished - the last one), the
  violations report (`test-docs.py active <folder>/violations`; none - "no violations" and the last closed one),
  quality - the measurement files of this work.
- **Rule differences** - for the project, from any rules file, by the address of the item (file -> section -> item)
  and with the same numbers: "`<file> -> <section> -> 3.4` (replaces): ...", "`... -> 2.1` - removed: why",
  "`... -> 3.101` - new: ...". A new work - check them against its rules: still in force - update the address, the
  rule itself allows it now - remove.
- **Steps** - as a table: step, started, finished, done (%), what is done, tests new / changed / deleted
  (`414 / 0 / 0`, by test methods; at the bottom - "Total"); a step larger than the plan norm - "large, split into
  plans".
  - The tests of a step - the sum of the done rows of all plans of the work with this step:
    `test-docs.py steps <folder>/plan`.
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
| unit tests overall, % | 60 | 60 |
| business logic, % | 80 | 70 |
| key parts, % in each class | 80 | 80 |
| plan norm, of work with AI | 3-4 h | 3-4 h |

Business logic: 70 instead of 80 - `<why>`; allowed by `<who>`, `<date>`.

## Form

- The first line - `<!-- file version <number> -->`: the number from the same line at the start of this skill; the file
  was created or brought to the sample - put it or update it.
- Short lines; something long - as a list, one item per line.
- Anything like `<...>` - in backticks: otherwise a Markdown viewer takes it for a tag and hides the text after it.
- Links - real ones, to the files and folders of the project; the document keys (`MAIN`, `ISSUES`) are not written
  into the file itself.
- The names of the sections and columns - exactly as here.
