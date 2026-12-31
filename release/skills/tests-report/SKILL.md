---
name: tests-report
description: Report to the human about a test work - on the screen, not into a file: how many % are done of the whole work and of the current step, hours spent / left, tests written / left, the coverage by the last run and about now, what we work on, questions to the human. Use when the human asks for "a report", "the morning report", "what is done", "how much is left", "how are the tests going", and when the flow says so - the work is finished or it cannot go on without the human's answer. Invoked as /tests-report [<backend|e2e|frontend>].
---
<!-- file version 2.2.0-dev.1 -->

# /tests-report - report to the human

Parameter - the test kind, usually not needed. None:
- this session writes tests - its kind;
- it does not, but one kind is installed in the project or only one work is active - that one;
- otherwise - ask which one.

`<docs>` - two levels above the real skill folder (`readlink -f`); `<part docs>` - `<docs>/<kind>/` or `<docs>` itself:
where `<kind>-test-flow.md` lies; the paths of the documents - from `<docs>/documents.md`.
The script - `python3 -I <docs>/tools/test-docs.py <command> ...` (below - `test-docs.py`).

- Only on the screen: there is no file, the documents are not changed.
- At any moment, also in the middle of the work: shown - we go on working.
- In the language of the human.

**Scripts** - not a ready tool but an idea: they show what we want to get. We tried to make them work at once, but before
the first run in a project AI reads the script and fits it to the project: paths, names, the build. What it fixed - a
line in the main file. `WARNING`, `ERROR`, `NOT MEASURED` in the output or an exit code that is not 0 -> we do not trust
the result: AI finds the cause, fixes it and runs again.

## Where the numbers come from

- **Work** - `test-docs.py work-active <part docs> <kind>`; no active one - the last one from the main file (`MAIN`), in
  the heading - "finished".
- **Hours and tests** - `test-docs.py progress <work folder>/plan`: what is done by steps and what is left in the active
  plan. Left outside the plan - "Next" of the main file: add it to its step. A step without plans (**example:** the
  analysis) - from "Steps" of the main file.
- **Done, %** - by hours: spent / (spent + left); a finished step - 100%. Not by the number of tests: they differ in
  size.
- **Will be finished at about** - the time now + the hours left for the whole work, with the final measurement and the
  closing. Rounded up to half an hour, not today -> with the date. Cannot go on without the human's answer -> "after the
  answer - about 2 hours more". The work is finished -> no such line.
- **Coverage** - the last full run, with its date, from the main file; "Start" - the measurement at the start of the
  work, from the same place. "About now" - to the covered lines add the size of the plan rows done after that run.
  E2e - the main paths passed, they are counted exactly.
- **Catch errors** - the sum of the checks after the plans (the results under the tables of the plans): how many were
  caught, how many weak tests were found and fixed, how much time it took.
- **Quality** - only when the work is finished: the average score "before" and "with rules" from the quality file
  (`QUALITY`). One overall number; the scores by criteria are in the file itself. "Before" was not measured -> only
  "now".
- **Issues** - the table "Open" of the `ISSUES` list; new ones - written down since the start of the work.
- An approximate number -> with the sign `~`. Nothing to count it from -> "not known", we do not make it up.

## Form - in order

First - what is needed from the human, then the rest. Short: no empty rows and blocks (**example:** no questions - no
block of questions).

**Example:**

> ### ☀️ Backend, work 2, 30.12 07:40 - 60% done
>
> 🏁 **The whole work will be finished** at about 20:00 on 30.12
>
> ❓ **Waiting for an answer:** 2 questions
> 1. The command `<command>` is needed: it was refused while you were away. I suggest: run it now. Row 7 waits, I do
>    the rest.
> 2. The discount at the boundary - 10% or 15%? I suggest: 10%, as in the code.
>
> **The whole work**
>
> | Step | Done | Hours: spent / left | Tests: written / left |
> |---|---|---|---|
> | ✅ 0. Analysis | 100% | 2 / 0 | - |
> | ✅ 1. Existing ones in order | 100% | 5 / 0 | 40 fixed |
> | ✅ 2. Findings of code checks | 100% | 1 / 0 | 8 / 0 |
> | ✅ 3. Unit tests | 100% | 6 / 0 | 210 / 0 |
> | ▶️ **4. Integration tests** | **40%** | **4 / 6** | **60 / 90** |
> | ⬜ 5. The rest | 0% | 0 / 3 | 0 / 40 |
> | ⬜ Last: do they catch errors | 0% | 0 / 3 | - |
> | **Total** | **60%** | **18 / 12** | **278 / 130** |
>
> **Now: step 4, plan `plan-2026-12-30.md`**
>
> | What we work on | Tests: written / all |
> |---|---|
> | ✅ Orders: creating and cancelling | 25 / 25 |
> | ▶️ Payment: refund | 12 / 20 |
> | ⬜ Reports: export | 0 / 15 |
>
> **Coverage**
>
> | | Start | Last run, 29.12 23:40 | About now | Goal |
> |---|---|---|---|---|
> | All tests | 46% | 74% | ~78% | - |
> | Business logic | 52% | 81% | 81% | 80% ✅ |
> | Key parts | 41% | 72% | ~76% | 80% |
>
> 🎯 **Catch errors:** 14 of 15; the checks found 4 weak tests, 3 are fixed; took 35 minutes
> 🐞 **New issues:** 4, critical 1 - `<link to the list>`
> ⚠️ **Did not work out:** `<what and why, one line>`
> ➡️ **From you:** answer the questions, look through and commit

**The work is finished** -> "finished" in the heading, no block "Now", one line before "Catch errors":

> ⭐ **Test quality:** was 4.2 → now 7.4 of 10

- Steps - all steps of the flow of this kind, in order; the coverage rows - as in the main file, the goals - "Agreed".
- "What we work on" - the rows of the active plan, without sub-rows.
- Questions - from the active plan ("Questions" under the table), each with the recommended option. The commands
  refused without the human - first.
