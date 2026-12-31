---
name: tests-plan
description: Test work plan - what to write inside: a table of rows with ticks, "Total", the progress of the work; creating, renaming and deleting the file - by the flow of the test kind. What to write where - by a parameter: the plan name base (the path of the PLAN key in documents.md without the date), the flow of the test kind gives it. Use when the flow says to make, keep or close a plan, or when asked "new plan", "close the plan", "count the total". Invoked as /tests-plan <name base> [what to do].
---
<!-- file version 2.2.0-dev.1 -->

# /tests-plan - test work plan

Parameter - the plan name base: a path without the date (key `PLAN` in `documents.md`, in the work folder); none -
ask. What to take into the plan, how much and when to make the next one - by the flow of the test kind; creating,
renaming and deleting the file - also by the flow ("0. Documents -> 0.7"); here - what to write inside.

- "Total" - only by the script, do not count by hand: `python3 -I <docs>/tools/test-docs.py total <plan>`; `<docs>` -
  two levels above the real skill folder (`readlink -f`).

**Scripts** - not a ready tool but an idea: they show what we want to get. We tried to make them work at once, but before
the first run in a project AI reads the script and fits it to the project: paths, names, the build. What it fixed - a
line in the main file. `WARNING`, `ERROR`, `NOT MEASURED` in the output or an exit code that is not 0 -> we do not trust
the result: AI finds the cause, fixes it and runs again.

## New plan - what is in it

1. The first line - `<!-- file version <number> -->`: `test-docs.py new` puts it.
2. The table - below; hours and tests - an estimate before the work starts.
3. `test-docs.py total <plan>`.

## Table

Rows - what we do, sub-rows - `1.1`, `1.2`; a sub-row has no goal and no numbers - they are on the row.

| Done | # | What we do | Step | Goal | Time with AI / actually spent, h | Tests new / changed / deleted | Files in total | Comment, assumption |
|---|---|---|---|---|---|---|---|---|
| [x] | 1 | Broken, disabled and unstable - fix | 1 | `RULES -> 2. General -> 2.4-2.8` | 2 / 2.5 | 0 / 10 / 0 | 2 | |
| [x] | 1.1 | `ATest` - on a replaceable clock | | | | | | |
| [x] | 1.2 | `BITest` - does not depend on the run order | | | | | | |
| [ ] | 2 | Duplicate tests - delete | 1 | `RULES -> 2. General -> 2.1` | 1 | 0 / 0 / 12 | 9 | 2 tests stay: the old file format is still accepted, allowed (decision of <date>) |
| [ ] | 3 | Native image tests | - | - | 1 | 3 / 0 / 0 | 1 | urgent, request of <date> |
| | | **Total** | | | 4 / 2.5 | 3 / 10 / 12 | 12 | |

- **Done** - `[x]`: done and the changed test classes are green; a row with sub-rows - when all its sub-rows are
  done.
- **Step** - the number of the flow step or "-" (a request, something urgent).
- **Goal** - the goal item by the address of headings, with the rules key: `RULES -> <section> -> <item>`.
- **Time with AI / actually spent, h** - the time with AI is written before the work starts, so that the size is seen
  in advance; actually spent - when the row is done (`2 / 2.5`); the hours - "Time with AI" (`TERMS` in
  `documents.md`). Count by a number: the size of the row / the pace. The size - in what the goal of the row measures
  (**example:** lines of code up to the coverage norm, old tests, errors of the last step); the pace - how much of
  such size per hour was actually spent in the past plans, of all works of this kind; no past plans - by the first
  done row of this plan, and recount the other rows at once. After each plan - recount the pace and the hours left.
  The violations report and "Next" of the main file count hours the same way.
- **Tests new / changed / deleted** - test methods, a method with parameters counts once; before the work starts - an
  estimate, when the row is done - the fact. A test moved to another class or renamed - changed. The steps of the
  main file are summed from this column (`test-docs.py steps <base>`).
- **Comment, assumption** - where the work departs from the goal: from which item, how many tests, why; whether it is
  allowed - "allowed (decision of <date>)"; what still needs agreeing. Nothing to say - empty.

## While working

- A row is done -> `[x]`, "actually spent", tests - the fact; `test-docs.py total <plan>`.
- Under the table, if there is something to write:
  - "**Questions:**" - questions to the human: the question itself, the recommended option, which rows wait for it;
    answered - the answer goes there too, a general one - into the main file. A command that was refused without the
    human is a question too;
  - "**Catch errors:**" - the result of the check after the plan (flow, "3.4"): how many were caught, did it help, how
    long it took, what we change in the next plan.

    **Example:**
    ```text
    Catch errors: 3 of 5 -> after the fixes 5 of 5, took 12 minutes.
    Did it help: yes, 2 weak tests found - a discount at the boundary, someone else's role; fixed.
    Next plan: boundaries are checked from the start; more errors, 6-7.
    ```
  - "**Done differently:**" - AI found a better way than the one in the flow ("The main thing: the goal is firm, the
    way is free"): what, why, what came out.

    **Example:**
    ```text
    Done differently: past bugs from git were not brought back - the whole history is one commit; took complex places.
    Caught 4 of 4.
    ```
- Rows with ticks - only in the plan. Agreed on something within the plan (for example, "these rows first") - as text
  in the plan. Had to rework it - edit the same file.
