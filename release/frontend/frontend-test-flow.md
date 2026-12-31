<!-- file version 2.2.0-dev.1 -->
# Frontend tests - how to reach the goal

The goal - `RULES` ("Frontend tests - how it should be"), terms - `TERMS`; document keys and their paths -
`documents.md`. References to items - by the address of headings, not by a bare number: to an item of this file - by
its number in quotes (**example:** "3.2"), to an item of the rules - with the key (**example:**
`RULES -> 2. General -> 2.5`).

## The main thing: the goal is firm, the way is free

- The goals and the rules say what the result must be. How to get there - AI decides.
- The way written here is the default. There is a better one -> do it the better way, no need to ask.
- Better means the same result or a stronger one. Faster but weaker is not better.
- A step gives nothing in this project (**example:** git has no usable history) -> replace it with another one or skip
  it.
- Done differently -> one line under the plan table: "Done differently: what, why, what came out".
- The freedom is only in the way. The goals and the bans are changed by the human.

## 0. Documents

What to write inside a document - the skill; we pass it the document path as a parameter.
Skills - in [`skills/`](../skills/) next to `documents.md`; not connected - read the `SKILL.md` of the one you
need and follow it.

Every document a skill writes has the first line `<!-- file version <number> -->`: the version of the sample it is
written by.
The plan and the violations report get it from `test-docs.py new`, the other documents - from their skill.

Creating, renaming and deleting - only here, only with the script
`python3 -I <docs>/tools/test-docs.py <command> ...` (below - `test-docs.py`);
`<docs>` - the folder with `documents.md`: above this file or this one.
`<VIOLATIONS>`, `<PLAN>`, `<QUALITY>` in the commands - the path without the date, as in `documents.md`; `<WORK>` in
it - the folder of the active work ("0.2"). The text in `--title` and `--note` - in single quotes; every `close` -
with `--links=<part docs>`: the script fixes the links to the renamed file or folder in all `.md` files of this
folder and the folders inside it. Closed documents are not edited - only the links to renamed files, and the script
fixes those.
A file with this name already exists but was not made by the skill - ask the human, do not overwrite it.

The scripts - in `<docs>/tools/`: they are templates, they are fitted to the project anyway. They do not fit
the project or have an error -> AI fixes them itself; what was fixed - a line in the main file. What a script must
do - where it is called.
`WARNING`, `ERROR`, `NOT MEASURED` in the output or an exit code that is not 0 -> the numbers are not trusted: AI finds
the cause, fixes the script, the settings or the document and runs it again.

Numbers - in one place: coverage, the number of tests and the run time - in the main file ("0.1"), the quality score -
in the quality file ("0.6"); in the other documents - a link to them, not the number.

### 0.1 Main file - `MAIN`

Skill `/tests-work frontend` - the sample of the main file; key and path -
[`documents.md` -> 1.2 Tests](../documents.md#12-tests).

The current state, the general agreements and the works; always exists. We update it by the skill's sample after
every plan ("3.3") and after every full run ("3.2"). Coverage - the same numbers as in the analysis
("2. Analysis" -> 2). A work - its own section:
- "Goals": "Initial" - the norms of `RULES -> 1. Coverage`, "Agreed" - after the talk with the human
  ("2. Analysis" -> 3); we work by "Agreed";
- "before -> after", steps, "Next".

- **Creating** - when the rules are installed; no file (the rules were just copied) - by the skill, with a new work
  ("0.2"): `frontend-testing.md`, one, without a date.
- **Not as in the sample** (the rules were updated) - bring it to the sample with the skill.
- **Renaming** - no.
- **Deleting** - no.

### 0.2 Work folder - `WORK`

Skill `/tests-work frontend` - a new work; key and path - [`documents.md` -> 1.2 Tests](../documents.md#12-tests).

The plans of the work ("0.7") and its violations reports ("0.3"). One is active - without `-success` and
`-invalid`; the work in the main file ("0.1") - its section, with a link to the folder.

- **Creating** - by the skill: there is no active work ("1. Before you start") or the human asks for a new one:
  `test-docs.py work-new <part docs> frontend` -> `frontend-work-<N>-<YYYY-MM-DD>`.
- **Renaming** - a note in the main file:
  - **finished** - all steps and the final quality measurement ("4") ->
    `frontend-work-<N>-<YYYY-MM-DD>-success`: `test-docs.py close <folder> --as=success --links=<part docs>`;
  - **interrupted** - the human started a new one, this one is not finished ->
    `frontend-work-<N>-<YYYY-MM-DD>-invalid`; done by the skill, after the human's "yes".
- **Deleting** - no.

### 0.3 Violations report - `VIOLATIONS`

Skill `/tests-violations frontend <report>` - the path of the active report; key and path -
[`documents.md` -> 1.2 Tests](../documents.md#12-tests).

Lies in the work folder ("0.2"). Exists while there are violations: one is active - without `-invalid`; there is no such
one - there are no violations. Coverage and missing tests (group 1) after step 0 - in the main file ("0.1"), not here.

- **Creating** - at step 0 (the result of "2. Analysis", items 1 and 3) and when violations in groups 2, 3, 4, 5
  appear again; in the middle of step 1 - no, the progress is seen in the plan; no tests yet - we do not create it.
  In order:
  1. the name of the new one - `test-docs.py name <VIOLATIONS>`:
     - **first of the day** -> `violations-<YYYY-MM-DD>.md`;
     - **second of the day** -> `violations-<YYYY-MM-DD>-2.md`;
  2. an active one exists (`test-docs.py active <VIOLATIONS>`) -> rename it (**replaced by a new one**, below);
  3. the file with the title and the creation date - `test-docs.py new <VIOLATIONS> --title='Test violations report'`;
  4. `test-docs.py keep <VIOLATIONS> 5` (**Deleting**, below).
- **Renaming** - a note at the top; old ones are not converted to new rules:
  - **replaced by a new one** -> `violations-<YYYY-MM-DD>-invalid.md`, "Replaced by `<new>`":
    ``test-docs.py close <old> --as=invalid --note='Replaced by `<new>`'``;
  - **no violations left** -> `violations-<YYYY-MM-DD>-invalid.md`, "Violations closed
    <YYYY-MM-DD>": `test-docs.py close <report> --as=invalid --note='Violations closed <YYYY-MM-DD>'`.
- **Deleting** - we keep at most five: `test-docs.py keep <VIOLATIONS> 5` after every new one (**Creating**,
  step 4), the script deletes the oldest.

### 0.4 Issues list - `ISSUES`

Skill `/tests-issues <ISSUES> <ISSUES-COMMON>`; keys and paths -
[`documents.md` -> 1.1 General](../documents.md#11-general).

Issues of the part - `ISSUES`, issues of several parts at
once - `ISSUES-COMMON`. In there - bugs the tests found ("1. Before you start") and tests to delete ("3.2"). Always
exists.

- **Creating** - before the start ("1. Before you start"); no issues - "None found, checked <YYYY-MM-DD>":
  - **of the part** -> `project-issues-frontend.md`;
  - **common** -> `project-issues-common.md`.
- **Renaming** - no.
- **Deleting** - no.

### 0.5 Key parts - `KEY-PARTS`

Skill `/tests-key-parts <KEY-PARTS>`; key and path - [`documents.md` -> 1.1 General](../documents.md#11-general).

- **Creating** - before the work starts ("1. Before you start"), if the project has no list yet, or on request:
  `key-parts.md`, one for the whole system.
- **Updating** - the list is out of date: since the commits in its header (`git diff --name-status <commit>` in every
  repository) files from its table have changed -> update only those rows; a new entry point has appeared
  (REST controller, scheduled job, exchange with another system) -> check whether it is a new key part. None of
  this -> the list is up to date, no matter how many commits have passed.
- **Renaming** - no.
- **Deleting** - no.

### 0.6 Test quality - `QUALITY`

Skill `/tests-quality frontend <file>`; key and path - [`documents.md` -> 1.2 Tests](../documents.md#12-tests).

A file per measurement. In a work - two measurements: at the start ("2. Analysis" -> 5) and the final one
("4. Checking quality"); there were no tests at the start - one, "with rules". Also - a separate measurement when
the human asks (**example:** measure again by a new version of the method).

- **Creating** - at every measurement, the name - `test-docs.py name <QUALITY>`:
  - **first of the day** -> `frontend-testing-quality-<YYYY-MM-DD>.md`;
  - **second of the day** -> `frontend-testing-quality-<YYYY-MM-DD>-2.md`.
- **Renaming** - no.
- **Deleting** - no.

### 0.7 Plan - `PLAN`

Skill `/tests-plan <PLAN>`; key and path - [`documents.md` -> 1.2 Tests](../documents.md#12-tests).

How we plan the work - "3.3". One is active - without `-success` and `-invalid`.

- **Creating** - in order:
  1. the name of the new one - `test-docs.py name <PLAN>`:
     - **first of the day** -> `plan-<YYYY-MM-DD>.md`;
     - **second, third of the day** -> `plan-<YYYY-MM-DD>-2.md`, `-3`;
  2. an active one exists (`test-docs.py active <PLAN>`) -> rename it (below);
  3. the file with the title and the date - `test-docs.py new <PLAN> --title='Test work plan'`.
- **Renaming** - a note at the top:
  - **finished** -> `plan-<YYYY-MM-DD>-success.md`, update the main file ("0.1"):
    ``test-docs.py close <plan> --as=success --note='Done <YYYY-MM-DD>, next - `<next plan>`'``;
  - **finished, there will be no next one** (the work is finished) -> the same, `--note='Done <YYYY-MM-DD>'`;
  - **replaced by a new one** -> `plan-<YYYY-MM-DD>-invalid.md`:
    ``test-docs.py close <plan> --as=invalid --note='Replaced by `<new plan>`; <why, if we know>'``; into the new one -
    only what is not done, rows are numbered from 1.
- **Deleting** - plans are deleted only by the human.

## 1. Before you start

- **Work** - there is no active one (`test-docs.py work-active <part docs> frontend`) -> a new one ("0.2"), skill
  `/tests-work frontend`; its goals - also as a question, "Agreed" - after the human's answer.
- **May the code be changed if a test finds a bug.** By default - **not at all**: the test pins the current behavior,
  the bug goes to the issues list ("0.4") with a link to the test. The answer - always into the main file
  ("Agreements"): "not at all" or the permission - who, when, what may change. After that - see the main file.
- **Key parts and main paths** - the `KEY-PARTS` list ("0.5") is ready: without it the coverage of key parts cannot be
  counted and it is unclear what to do first; critical first.
- **Test repository** - `REPO`; none - the human creates it, AI does not create repositories.
- **Tools** - before the analysis check that the machine has everything the project is built and the tests are run
  with, and in the right versions; what is needed - by the project's files (**example:** JDK and Gradle, Node, Docker,
  Playwright). Something is missing -> tell the human in one list: what, which version and what for; the human
  installs it, or AI after their "yes".
- **Long runs** - the last step ("3.1") and the quality check ("4"): one error at a time in a copy of the code. How
  long - AI estimates it; after the first errors - make it exact in the main file. The human decides before the start:
  do it without them or wait for "yes". The check after a plan ("3.4") is short, we do not ask about it.
- **Permissions and working without the human** - [`frontend-permissions.md`](frontend-permissions.md). At every start,
  before the analysis: open the file and do "1. Check at the start". The human leaves -> also "2. The human leaves".
  After the context is compacted - read it again.

## 2. Analysis

1. We check all tests against every item of `RULES`.
2. We measure coverage. We compare with these numbers after every full run.

   With the runner's tool (`RULES -> 6. Recommended technologies -> 6.1`); generated code and copied libraries are
   excluded in its settings, the list of exclusions - in the main file ("0.1", "How we write tests here").
   The report has all code files, not only those the tests loaded (**example:** Jest - `collectCoverageFrom`,
   Vitest - `coverage.include`).
   Numbers - by the script from the runner's report `coverage-summary.json` (**example:** Vitest and Jest - report
   `json-summary`): `python3 -I <docs>/tools/frontend-coverage.py <config> <coverage-summary.json>`, `--files` - the
   key part files below the norm. The config - `tools/frontend-coverage/<repo>.json` where you keep the project
   documentation: which files are wiring, which components only show data, which files belong to key parts; the
   fields - at the start of the script `<docs>/tools/frontend-coverage.py`.

   1. overall;
   2. logic;
   3. key parts;
   4. components with logic: how many of all have a test.
3. **After the first analysis - is every goal item reachable** and how many hours it takes with AI. Not reachable or a
   lot of work -> why and a recommendation: how far to lower the norm or what to do to reach it. We discuss it
   with the user; lower - only with their permission and for each item separately. The result - into the first
   violations report ("0.3") and into "Agreed" of the goals of the work ("0.1"): filled always, after the talk with
   the human; what is changed - under the table: why, who, when.

   We lower the coverage norm the same way as any goal item: this is how `RULES -> 2. General -> 2.9` works for
   coverage.
4. **Rule review.** AI proposes what to add to the goal, change or remove for the project, and why. We decide
   together -> the main file ("0.1"), "Rule differences".
5. **Test quality** - the "before" point: 16 criteria, mutation testing of key parts and reverting fixes of
   past bugs (we put an old fixed bug back into the code for a while and see whether the tests catch it). Skill
   `/tests-quality frontend <file>`, a new file ("0.6"),
   method - [`frontend-test-quality-method.md`](frontend-test-quality-method.md).
   The final measurement - "4. Checking quality".

## 3. Plan and work

### 3.1 Steps

**Step 0. The first report** - before any changes: the analysis ("2. Analysis"), the first violations report ("0.3")
and the main file ("0.1"). This is the starting point: "Started" of the work in the main file. No tests yet -
step 0 is short: coverage "0 of N", an estimate of hours for everything, the main file; no violations report, the
"before" quality is not measured.

**Step 1. Existing tests - put in order.** No new tests are written.

1. **Broken, disabled and unstable** - always fixed at once; failing now and then - reworked.

   `RULES -> 2. General -> 2.3-2.6`.
2. **Correctness of the written tests:** duplicate tests - mark for deletion; a test on the wrong level - move it to
   its level (this is not a new test); a test that checks the wrong thing - mark for deletion; a test that checks
   nothing - fix it.

   `RULES -> 2. General -> 2.1, 2.2`; missing tests - in steps 3 and 4.
3. **Structure** - by the structure items in `RULES`, in order.

   `RULES -> 3. Structure`, in order: places and names -> shared helpers -> data files.
4. **Everything else that needs no new tests.**

   `RULES -> 2. General -> 2.8`: personal data - made up. Tests of generated code - mark for deletion.

**No tests yet** (not a single test in the part repository) - step 1 is different: what the tests cannot run without,
and the skeleton.
A skeleton or tests made without the rules is not "no tests yet": the usual step 1, we check them against the rules.

Step 1 - test setup (`RULES -> 6. Recommended technologies`): the runner, coverage, the run command - into the main
file ("0.1"); one logic test and one component test of a critical part - a sample of the structure for the rest.

**Step 2. Findings of code checks** - there are reports of a code check for vulnerabilities -> a test for every
finding of high and medium importance; low ones - not by default. The code may not be changed ("1. Before you
start") -> the test pins how it is now, the finding goes to the issues list ("0.4").

**Steps 3 and 4. Logic and component tests** - old tests are brought to the
rules, the missing ones are written up to the norms of the work ("Agreed", "2. Analysis" -> 3) and up to
completeness - what to check for it is said in the goal items of the step (below). Inside a step - by key parts and
main paths, critical first: if time runs out, the important part is done.

- Step 3 - logic tests: `RULES -> 1. Coverage`, `RULES -> 4. Logic tests`.
- Step 4 - component tests: `RULES -> 5. Component tests`; permissions on the screen (1.4), variants where bugs were
  before (1.5).

**Last step. Do the tests catch errors**
- Condition: the goals of all steps are reached.
- Goal: check whether the tests catch errors, and where they do not - fix the tests or add new ones.
- How: in a copy of the code (a clone of the repository) put in one error at a time, the tests after each: all of them
  or only those that run the code with the error (which ones - AI decides). No test failed -> fix an existing test, if
  that is simpler, or add one new test that catches it; the coverage does not drop.
  Those caught after the plans ("3.4") count and are not repeated. Which errors - these by default; there are
  more useful ones -> take your own:
  - mutants - about 2 per critical file from `KEY-PARTS`: more in a complex one, fewer in a simple one; the kinds - in
    the quality method (criterion 14);
  - common to all screens - one error on each screen of the main paths: the links at the top of the page, the
    "please wait" sign, the protection from sending twice, a request error; errors also in the screen markup
    (template, JSX), not only in the logic;
  - past bugs - revert fixes from the git history that are still in the code and revert with one change
    (criterion 15). The history is not usable (**example:** messages about nothing, everything in one commit) -> do not
    dig, take errors where the code is complex.
- Done: each error put in is caught by a test. Not caught, but the user will not notice it or a test cannot
  catch it -> a line in the plan with the reason.

### 3.2 Rules for all steps

- **Before any test work - a row in the plan ("3.3")**, and then we follow it. Something is agreed: within the plan -
  into the plan, general - into the main file ("0.1").
- **We leave alone what already follows the rules:** the test passes, will not start failing over time, does not fail
  randomly and is written by all goal rules.
- **Nothing is skipped:** what is not done goes to "Next", and so from plan to plan: the unfinished, the not checked,
  the violations.
- **Structure first - always:** new tests - only by all goal rules and on the structure of step 1; structure
  violations found later - those first.
- **The line-by-line coverage report is a working tool:** what the tests cover, we look up in it; we do not guess by
  the names of tests and files. No report or it is old - make it first.
- **Any test is deleted only when** it has been replaced by a correct one of ours or is no longer needed. Until then -
  we mark it in the issues list ("0.4", "Tests to delete"), with a link to the report row or the plan table row that
  says why. And also only if the coverage after the deletion is not below the norm of the work
  ("Agreed", "2. Analysis" -> 3); below the norm -> `RULES -> 2. General -> 2.9`. A marked test is not disabled
  (`RULES -> 2. General -> 2.4`). We delete before the run and the commit. Broken and disabled tests are not marked
  but fixed at once (step 1).
- **Full run** - required before a commit.
  All tests with coverage and the frontend build; the commands - in the main file ("0.1"). During the work the changed
  test files are enough.
- **After a full run** -> the main file ("0.1"): new numbers, dropped -> why, as text after the table; new violations
  appeared -> the violations report ("0.3").
- **Many changes -> suggest an intermediate commit**, without waiting for the end of the plan.
- **All tests in a commit are green.** Not one failing test in a commit.

### 3.3 Plan - `PLAN`

The plan file - skill, creating, renaming, deleting - "0.7".

- **One is active.**
- **Size** - 3-4 h with AI.
- **Content** - by default by step, in order; other work may be taken too - a request, something urgent.
- **A step larger than the norm** -> several plans.
  How to cut: logic - by key parts, critical first, large - by folders; components - by the screens of the main
  paths; findings of code checks - high, then medium.
- **Next plan** - from "Next" of the main file ("0.1"), when the current one is finished; not made in advance - future
  work is only in "Next".
- **A step is done as a whole** - when nothing of it is left in "Next" and the coverage numbers ("2. Analysis" -> 2)
  are checked after a full run.

### 3.4 After a plan - do its tests catch errors

The plan is done -> before the full run and the commit we put in errors one at a time, after each - the tests of this
plan. So a weak test is seen at once, not at the last step ("3.1").

- **It can be checked fast** (seconds, without a rebuild) -> as many errors as AI finds useful.
- **A heavy restart or a rebuild is needed** -> only the most critical and suspicious places. Suspicious - AI itself is
  not sure that the test will catch the error, the code is complex or there have been bugs here already.
- **First we look for a fast way.**
  Here this is a run of only the test files of the plan, without building the application: the script - in the quality
  method (criterion 14, "After a plan").
- **Which errors and how to run them - AI decides:** from the list of the last step or its own, non-standard ones; with
  our script, in its own way or with a tool that is already in the project. It sees no point (**example:** the tests
  were only renamed or moved) -> it skips the check.
- **Time - about 15 minutes per plan.** A bit more is fine: what was started is finished. Not enough time -> to the last
  step.
- **Not caught** -> one attempt: fix the test or add one, the same error - once more. Again not -> a line in "Next" of
  the main file ("0.1"), go on.
- **Errors - only in a copy of the code** or in the replaced response; the working copy is not touched.
- **Result** - in the plan under the table: what we broke, how many were caught, how long it took and **did it help**:
  which weak tests were found and fixed. Skipped - why.
- **AI changes the next plans by the result:**
  - many not caught -> more errors in the next plan, check similar tests of the past plans too;
  - a weakness repeats (**example:** boundaries are not checked) -> into "How we write tests here" of the main file
    ("0.1"), new tests are written with it from the start;
  - several plans in a row everything is caught -> fewer errors, only the suspicious places.

## 4. Checking quality

The work is finished - all steps are done, the last one too ("3.1"), the goals are reached -> the quality analysis
once more, with the same measure as in "2. Analysis" -> 5: the "with rules" point.
Skill `/tests-quality frontend <file>`, a new file ("0.6").

- 16 criteria - "before" and "with rules"; what got worse - highlighted. The "self" score (what an "improve the
  tests" request without the rules would give) - only on request.
- A link to the result - in the main file ("0.1").
- Errors in the code (criterion 14) - two lists:
  - the same as at "before" - a comparison at the same places;
  - a new one - chosen by a separate agent or a new session that did not write the tests: by the code, without
    opening the tests, not from the "before" list, not from the checks after the plans ("3.4") and not from the last
    step ("3.1").

  The score - by the new list; the same one - a line next to it.
- The check is the last thing: not caught (a surviving mutant, an old bug) -> into the result and into "what to do
  next", no tests are added after the check.
- The check started too early (the goal of some step is not reached) -> do not ask the human:
  1. before new tests - choose other errors and other old bugs for the new check, write down their list;
  2. finish the step;
  3. the check again - on those chosen in item 1.
- There were no tests at the start -> there is no "before": only "with rules".
- The measurement is done, not started too early -> the work is finished: in the main file - "Finished", the work
  folder - `-success` ("0.2").

## 5. Report to the human

Skill `/tests-report frontend` - on the screen: how much is done of the whole work and of the step, hours, tests,
coverage, what we work on, questions. There is no document.

- **When** - every time AI stops: the work is finished; it cannot go on without the human's answer. Also - when the
  human asks how it is going.
- **A question came up and the human is not here** -> write it into the active plan ("Questions", skill `/tests-plan`)
  with the recommended option and do what does not depend on the answer. Stop only when nothing more can be done
  without the answers.
