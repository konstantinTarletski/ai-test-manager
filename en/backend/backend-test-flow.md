# Backend tests - how to reach the target

The target - `backend-test-rules.md` ("Backend tests - how it should be"), terms - `terms.md`. Target items are written as an address of headings, not as a bare number: in a plan and a report - with the file (`backend-test-rules.md -> 2. General -> 2.5`), further in the text - without it (`2. General -> 2.5`).

## 1. Before we start

- **May the code be changed when a test finds a bug.** By default - **not at all**: the test pins today's behavior, the bug goes to the part's `project-issues.md` with a link to the test. Changes allowed -> write down who, when and what may change.
- **Key parts of the system** - the list is ready (`key-parts-flow.md`): without it the coverage of the key parts cannot be counted and it is unclear what to do first.

## 2. Analysis

1. We check all tests against every item of `backend-test-rules.md`.
2. We measure coverage with the tool of the stack (Java - JaCoCo); generated code and copied libraries are excluded in its settings, the list of exclusions - in the main file ("3.2", "How the tests are written here"). We compare with this number after every full build:
   1. unit tests overall;
   2. unit tests of business logic;
   3. unit tests of key parts;
   4. integration tests overall;
   5. integration tests of key parts (if different);
   6. all tests together.
3. **After the first analysis - is every target item reachable** and how many hours it takes with AI. Not reachable or a lot of work -> why and a recommendation: how far to lower the norm or what to do to reach it. We discuss it with the user; a norm is lowered only with the user's permission and for each item separately (this is how `2. General -> 2.10` works for coverage). The result goes into the first violations report ("3.1"), lowered norms into the main file ("3.2", "Target" and "Reason").
4. **Rule review.** AI proposes what to add to the target, change or remove for the project, and why. We decide together -> the main file ("3.2"), "Rule differences".
5. **Test quality** - the "start" point: 16 criteria, mutation testing of the key part classes, reverted fixes of past bugs (the skill `/tests-quality backend`, the method - `quality/method.md` of the ai-test-manager repository). The result goes into `docs/tests/backend-testing-quality.md` of the part. At the end - once more ("5. Checking quality").

## 3. Main file and violations report

The main file - always, the violations report - while there are violations. Both and the plan ("4.3") are in the part's `docs/tests/`. Files `...-invalid.md` are not edited, except links to renamed files; plans are deleted only by the user, reports - "3.1".

### 3.1 Violations report - `backend-testing-violations-<YYYY-MM-DD>.md`

Made at step 0 (the result of "2. Analysis", items 1 and 3) and when violations in groups 2, 3, 4 appear again; not in the middle of step 1 - the progress is seen in the plan. Coverage and missing tests (groups 1, 5, 6, 7) after step 0 - in the main file ("3.2"), not here. A report is closed when all its violations are closed: it is renamed to `...-invalid.md`, at the top - "Violations closed <YYYY-MM-DD>". New violations appear - a new report, and the previous one goes to `...-invalid.md`, at the top - "Replaced by `<new one>`". Only a report without `-invalid` is valid; there is none - no violations. Old ones are not converted to new rules. At most 5 are kept: a sixth appears -> the oldest is deleted.

Title - "Test violations report <YYYY-MM-DD>"; the header says which step it belongs to: `Step 0 - the first report`, `Step 3`. The table has every target item; no empty cells: a value or "-". Something needs explaining -> as text after the table, briefly - before it.

| Target item | Violations | Where | Reachable | Time with AI, h | Why, recommendation | Checked |
|---|---|---|---|---|---|---|
| `backend-test-rules.md -> 2. General -> 2.5` | 0 | - | - | 0 | - | 2026-11-20 |
| `backend-test-rules.md -> 3. Architecture and structure -> Test code -> 3.1` | 3 | `A`, `B`, `C` | yes | 1 | - | 2026-11-20 |
| `backend-test-rules.md -> 1. Coverage -> 1.1` | 50% against a norm of 60%, 1700 lines missing | `X`, `Y` - the most uncovered code | yes, without the copied libraries | 0 | 3000 lines are outside libraries; count without them | 2026-11-20 |
| `backend-test-rules.md -> 1. Coverage -> 1.2` | - | - | - | - | - | not checked |

- **Violations** - a number; `0` with a date - checked, no violations; for coverage - how much there is now against which norm and how much is missing.
- **Where** - links to tests (classes, files); for coverage - the classes with the most uncovered code.
- **Reachable** - whether the target can be reached; no -> why and a recommendation ("2. Analysis" -> 3).
- **Time with AI, h** - pure coding: hours AI spends writing and running the tests to remove all violations of the item; waiting, discussions and the person's review are not counted. Estimated by the pace of the past plans (the "actually spent" column): after each plan, compare the estimate with the actual time and recount the hours left. The same for the hours in "Next" of the main file (3.2) and in the plan (4.3).
- **Checked** - the date of the check; not looked at - "not checked".

### 3.2 Main file - `backend-testing.md`

The current state and all general agreements. One file, updated after every plan ("4.3"). In this order:

- **Coverage** - the date in bold, the table under it (sample below); dropped since the last measurement -> why, as text under the table.
- **Links** - to the valid plan and to the valid violations report (there is none - "No violations"); to the line-by-line coverage reports - where they are, of which date and the command that makes them.
- **Steps** - as a table: step, started, done, done (%), what is done, tests new / changed / deleted (`414 / 0 / 0`, by test methods; a "Total" row at the bottom); a step larger than the plan norm - "large, split into plans". The tests of a step - the sum of the done plan rows with this step ("4.3" -> the "Tests" column). The work before the plans with this column - counted once by comparing the test methods at the start commit and now: changed and deleted - step 1; a new one - the step of the plan row that names its class; not named - by level: unit - 3, integration - 4, SQL and scheduled jobs - 5. Done (%) - rough: hours done against done plus left ("Next"); a finished step - 100; no hours of the done work - rough by plan rows: "~60". Updated after every done plan row.
- **Next** - what is in the steps but did not fit into the valid plan: by step, in one or two lines, with hours. A plan is made or replaced -> correct "Next".
- **Rule differences** - for the project, from any rule file, by the address of the item (file -> section -> item) and with the same numbers: "`backend-test-rules.md -> 3. Architecture and structure -> Test code -> 3.4` (replaces): ...", "`... -> 2.1` - dropped: why", "`... -> 3.101` - new: ...", "`documents.md -> 1. What lives where` (replaces): ...".
- **Agreements** - general ones; we go out of step order - here too.
- **Plan norm** - 3 to 4 h of work with AI, unless agreed otherwise.
- **How the tests are written here.**
- **Coverage history** - one table, a row per measurement: the date and the six numbers.

Commits are not written down - they are in git.

**2026-11-27**

| Coverage | At the start | Now | Target | Reason |
|---|---|---|---|---|
| unit tests overall | 41% | 55% | 60% | - |
| unit tests of business logic | 48% | 66% | 70% | lowered from 80%: <why>; allowed by <who>, <date> |
| unit tests of key parts | 52% | 78% | 80% | - |
| integration tests overall | 30% | 44% | - | no norm |
| integration tests of key parts | 35% | 61% | - | no norm |
| all tests together | 58% | 70% | - | no norm |

- **Coverage** - the same items as in the analysis ("2. Analysis" -> 2).
- **At the start** - the measurement at step 0 ("2. Analysis" -> 2).
- **Target** - the norm from `1. Coverage`; lowered ("2. Analysis" -> 3) -> the new one, and in "Reason" - why, who allowed it and when.

## 4. Plan and work

### 4.1 Steps

**Step 0. The first report** - before any changes: the analysis ("2. Analysis"), the first violations report ("3.1") and the main file ("3.2"). This is the starting point: the "At the start" column of the main file.

**Step 1. Existing tests - put in order.** No new tests are written.

1. **Broken, disabled and unstable** - always fixed at once; failing now and then - reworked. Failing the build on a failing test can be switched on at once, for ourselves, to see all failures. `2. General -> 2.4-2.8`.
2. **Correctness of the written tests:** duplicate tests - mark for deletion; a test on the wrong level - move it to its level (this is not a new test; the missing ones - in steps 3 to 5); a test that checks the wrong thing - mark for deletion; a test that checks nothing - fix it. `2. General -> 2.1, 2.2, 2.3`.
3. **Structure:** names and packages -> helpers and base classes -> files (CSV, JSON, copies) -> test data. `3. Architecture and structure -> Test code`, in the order of the items.
4. **Everything else that needs no new tests:** personal data - made up; integration tests - on the real application, through the real security filters, with mocks of external systems (our own services - only as an exception), on Testcontainers; scheduled jobs off in them. Tests of generated code - mark for deletion. `2. General -> 2.9`, `3. Architecture and structure -> Integration tests`, `4. Filters -> 4.2`.

**Step 2. Findings of code checks** - there are reports of a vulnerability check of the code -> a test for each finding of high and medium severity; low ones - not by default. The code may not be changed ("1. Before we start") -> the test pins how it is now, the finding goes to the part's `project-issues.md`.

**Steps 3 to 5. Unit tests, integration tests, the rest** - old tests are brought to the rules, the missing ones are written up to the coverage norm (lowered norms included, "2. Analysis" -> 3) and up to completeness - what to check for it is said in the target items of the step (the line below). Inside a step - by key parts, critical first: if time runs out, the important part is done. Step 5 - everything that did not fit into steps 3 and 4: SQL tests (mappers, repositories), scheduled jobs and the like.
Target items: step 3 - `1. Coverage`, `5. Unit tests`; step 4 - `6. Integration tests`; step 5 - `7. Other tests`, and for scheduled jobs also `1. Coverage -> 1.3`.

### 4.2 Rules for all steps

- **Before any test work - a row in the plan ("4.3")**, and then we follow it. Something is agreed: within the plan - into the plan, general - into the main file ("3.2").
- **We leave alone what already follows the rules:** the test passes, will not start failing over time, does not fail randomly and is written by all target rules (`4. Filters -> 4.1`).
- **Nothing is skipped:** what is not done goes to "Next", and so from plan to plan: the unfinished, the not checked, the violations.
- **Structure first - always:** new tests - only by all target rules and on the structure of step 1; structure violations found later - those first.
- **The line-by-line coverage report is the working tool:** what the tests cover is read from it; not guessed from the names of tests and classes. No report or an old one - make it first.
- **Any test is deleted only when** it has been replaced by a correct one of ours or is no longer needed - and coverage after the deletion is not below the norm - the one from `backend-test-rules.md` or the lowered one ("2. Analysis" -> 3); below the norm -> `2. General -> 2.10`. Until then it is marked in the part's `project-issues.md`, with a link to the report row or plan row that says why; not `@Disabled` (that would break `2. General -> 2.5`). Deleted before the build and the commit. Broken and disabled tests are not marked but fixed at once (step 1).

  | Test | Why (link) | Replaced by | Deleted |
  |---|---|---|---|
  | `<package>.ATest.method` | `tests/backend-testing-violations-<YYYY-MM-DD>.md` -> `4. Filters -> 4.2`: tests generated code | - | [ ] |

- **Build:** a full one, with coverage - required before a commit. During the work and at the end of a plan - not required, especially when the changes are small or a full build was made recently: running the changed test classes is enough.
- **After a full build** -> the main file ("3.2"): new numbers, dropped -> why, as text after the table -> new violations appeared -> a violations report ("3.1").
- **Many changes -> suggest an intermediate commit**, without waiting for the end of the plan.
- **All tests in a commit are green.** Not one failing test in a commit.

### 4.3 Plan - `backend-testing-plan-<YYYY-MM-DD>.md`

One is valid; the date - when it was made (`backend-testing-plan-2026-11-30.md`); the second and next plans of a day - with `-2`, `-3` and so on added (`backend-testing-plan-2026-11-30-2.md`). Title - "Test work plan <YYYY-MM-DD>".

- **Size** - 3 to 4 h with AI.
- **Content** - by default by step, in order; other work may be taken too - a request, something urgent. The "Step" column - the step number or "-".
- **A step larger than the norm** -> several plans. How to cut: coverage - by the importance of the files, critical first; existing tests - by violation, a large one - by module; findings of code checks - high, then medium; integration tests - by main path and controller; SQL and scheduled jobs - by query or job.
- **Next plan** - from "Next" in the main file ("3.2"), when the current one is finished; not made in advance - the future work is only in "Next".
- **Rows with ticks - only here.** Something agreed within the plan (for example, "these rows first") - as text in the plan. Had to rework it - edit the same file.
- **Finished** -> rename to `...-success.md`, at the very top, under the title: "Done <YYYY-MM-DD>, next - `<plan>`".
- **Replaced by a new one** -> rename to `...-invalid.md`, at the very top: "Replaced by `<new plan>`"; if we know why - why as well. Only what is not done moves to the new one; rows are numbered from 1.

Rows - what we do, sub-rows - `1.1`, `1.2`; a sub-row has no target and no numbers - they are on the row.

Example:

| Done | # | What we do | Step | Target | Time with AI / actually spent, h | Tests new / changed / deleted | Files in total | Comment, assumption |
|---|---|---|---|---|---|---|---|---|
| [x] | 1 | Broken, disabled and unstable - fix | 1 | `backend-test-rules.md -> 2. General -> 2.4-2.8` | 2 / 2.5 | 0 / 10 / 0 | 2 | |
| [x] | 1.1 | `ATest` - on a replaceable clock | | | | | | |
| [x] | 1.2 | `BITest` - does not depend on the run order | | | | | | |
| [ ] | 2 | Duplicate tests - delete | 1 | `backend-test-rules.md -> 2. General -> 2.1` | 1 | 0 / 0 / 12 | 9 | 2 tests stay: the old file format is still accepted, allowed (decision of <date>) |
| [ ] | 3 | Native image tests | - | - | 1 | 3 / 0 / 0 | 1 | urgent, request of <date> |
| | | **Total** | | | 4 / 2.5 | | | |

- `[x]` - done and the changed test classes are green; a row with sub-rows - when all its sub-rows are done. A step is done as a whole - when nothing of it is left in "Next" and coverage is checked ("4.2" -> "Build").
- **Time with AI / actually spent, h** - the time with AI is written before the work starts, so that the size is seen in advance; actually spent - when the row is done (`2 / 2.5`). At the bottom - "Total" the same way.
- **Tests new / changed / deleted** - test methods, a parameterized method counts once; before the work starts - an estimate, when the row is done - the fact. A test moved to another class or renamed - changed. The "Steps" of the main file ("3.2") are summed from this column.
- **Comment, assumption** - where the work departs from the target: from which item, how many tests, why; whether it is allowed - "allowed (decision of <date>)"; what still needs agreeing. Nothing to say - empty.

## 5. Checking quality

All steps are done ("4.1") -> the quality analysis once more, with the same measure as in "2. Analysis" -> 5: the "with the rules" point.

- 16 criteria - start, "AI alone" (an estimate: what a plain "improve the tests" request without the rules would give) and with the rules.
- Mutation testing of the key part classes and reverted fixes of past bugs: do the tests really catch errors.
- The result goes into `docs/tests/backend-testing-quality.md` of the part, a link - into the main file ("3.2").
- This is analysis only: not caught (a surviving mutant, a past bug) -> only into the result, the tests are not rewritten.
