<!-- file version 2.2.0-dev.1 -->
# 🔄 What the kit does and which documents it keeps

English | [Русский](../ru/DESCRIBE_FLOW.md)

AI works by the flow of its kind - `docs/<kind>/<kind>-test-flow.md` ([by folders](PROJECT-STRUCTURE.md#by-folders)) or
`docs/<kind>-test-flow.md` ([flat](PROJECT-STRUCTURE.md#flat)): steps in order, each with its own documents.
AI keeps the documents itself. How to install and run it - [HOW-TO-RUN-KIT.md](HOW-TO-RUN-KIT.md).

## Steps

### Before the start

- **Questions in one list** - the goals, may the code be changed, long runs, permissions; what they mean -
  [HOW-TO-RUN-KIT.md → 3. Questions before the start](HOW-TO-RUN-KIT.md#3-questions-before-the-start).
- **Permissions** - at every start AI checks by itself whether everything is allowed. It takes about 10 minutes; then
  it says that you can go.
- **Tools** - checks that the machine has everything for the build and the tests; what is missing - names it in one
  list.
- **[Key parts of the system](KEY-PARTS.md)** - there is no list or it is out of date → makes it: which parts matter
  and how much, the main paths of the user. Without it, it is unclear what to test first.
- **A new work** - its own folder and its own section in the main file; the goals - "Initial" from the rules.
- **Issues lists** - creates them empty: "None found, checked <date>".

### Step 0. Analysis - the "before" point

Before any changes:
- checks all tests against every item of the rules → **violations report** ([VIOLATIONS.md](VIOLATIONS.md));
- measures the coverage → **main file**;
- is every goal item reachable and how many hours it takes → we agree with you, "Agreed" → **main file**;
- suggests what to change in the rules for the project → you decide together, "Rule differences" → **main file**;
- measures the quality: 16 criteria, errors in a copy of the code, past bugs → **quality file**
  ([QUALITY.md](QUALITY.md)).

### Step 1. Existing tests - put in order

It writes no new tests: it brings the existing ones to the rules. No tests yet - it does what they cannot run without,
and the skeleton.

### Step 2. Findings of code checks

There are reports of a code check for vulnerabilities → a test for every finding of high and medium importance. In e2e
there is no such step.

### Steps 3 and on. New tests

It adds tests up to the goals - by key parts and main paths, the most important first: if time runs out, the important
part is done. Each kind has its own steps:
- backend - unit tests, integration tests, the rest (SQL, scheduled jobs);
- frontend - logic tests, component tests;
- e2e - new tests by the main paths through the screens.

### After every plan. Do its tests catch errors

A short check, about 15 minutes: AI puts in errors one at a time and runs only the tests of this plan.
- **Which errors and how many** - it decides itself. Fast - it checks more; a rebuild is needed - only the most
  important and suspicious.
- **A test did not notice an error** → AI fixes it.
- **The result** - in the plan: what was caught, did it help. AI changes the next plans by it.

Where the error is:
- backend and frontend - in a copy of the code;
- e2e - in the backend's response: it is replaced right in the browser, the stand is not rebuilt.

### Last step. Do the tests catch errors

The same, but over all the important code: it puts errors into a copy of the code one at a time and runs the tests. No
test caught an error → it adds a test that catches it. What was caught after the plans is not repeated.

AI decides which errors to put in:
- more in complex code, fewer in simple code;
- past bugs from the git history work well: it brings them back and looks whether the tests notice;
- the history is no good (**example:** everything in one commit) → it does not spend time on it, takes complex places
  of the code.

### Checking quality - "before → after"

By the same method as at the start ([QUALITY.md](QUALITY.md)) → a new **quality file**. Errors in the code - two lists:
the same as at the start, and new ones - an agent that did not write the tests chooses them. The work is finished → the
work folder gets `-success`.

## How the work goes

- **The goal is firm, the way is free.** The kit says what the result must be, and how to get there AI decides itself.
  It knows a better way - it does it its own way and writes in the plan: what, why and what came out. Only you change
  the goals and the bans.
- **In plans of 3-4 hours** of AI work: AI keeps such a piece in its head as a whole. One plan is active; the next
  one - from "Next" of the main file.
- **A new session goes on from the same place:** it opens the main file and the plan.
- **AI does not touch the application code - it only writes the bugs down** in the issues list, with a link to the
  test. You allowed changing the code - this is written in the main file.
- **What already follows the rules - it leaves alone.**
- **Numbers - in one place:** coverage, the number of tests, the run time - in the main file, the quality score - in
  the quality file.
- **You leave for the night** - AI asks all its questions before the analysis, then works on its own:
  - a question came up - it writes it down and does what does not depend on the answer;
  - a command was not allowed - it looks for another way, no worse; found none - leaves it until you are back.
- **In the morning - a report on the screen:** first what is needed from you, then how much is done and left, hours,
  tests, coverage. The work is finished - also the quality of the tests as one number: "before → after". You can ask
  for the report at any moment: `/tests-report`.

## Skills in the project

They are installed together with the kit, AI keeps the documents by them:
- `/tests-work` - a new work with its own goals; at the end it asks whether to start the flow;
- `/tests-quality` - quality measurement ([QUALITY.md](QUALITY.md)); can be run on its own, without a work;
- `/tests-violations` - violations report ([VIOLATIONS.md](VIOLATIONS.md)); can be run on its own;
- `/tests-key-parts` - key parts of the system ([KEY-PARTS.md](KEY-PARTS.md)); can be run on its own;
- `/tests-report` - a report on the screen: what is needed from you, how much is done and left; can be run in the
  middle of the work;
- `/tests-plan`, `/tests-issues` - AI calls them itself: the plan, the issues list.

## Documents

All of them - in the project's documents folder `docs/`. Common for all kinds - right in it, the documents of a kind -
in the kind folder (in the flat layout - also right in `docs/`). How it looks, by folders and flat -
[PROJECT-STRUCTURE.md](PROJECT-STRUCTURE.md).

Next to them are the kit files - the rules, the flow, the quality method, the skills, the scripts. The install puts
them there, AI does not change them - except the scripts: they are not a ready tool but an idea, AI fits them to the
project.

| Document | What is in it | When it appears | What happens to it later |
|---|---|---|---|
| **Main file** `<kind>-testing.md` | current coverage, agreements, works: goals, "before → after", steps, "Next" | at the install | updated after every plan and every full run |
| **Key parts** `key-parts.md` | the parts of the system, their importance, the main paths | before the first work starts | out of date - only the changed rows are updated |
| **Issues lists** `project-issues-<kind>.md`, `project-issues-common.md` | bugs the tests found, and tests to delete; the most critical on top, each with the risk and the hours to fix | before a work starts | a new finding - a new row |
| **Work folder** `<kind>-work-<N>-<date>/` | the plans and violations reports of this work | a new work | finished - `-success`, interrupted by a new one - `-invalid` |
| **Violations report** `violations-<date>.md` | what in the tests does not follow the rules | at step 0 and when violations appeared again | no violations left - `-invalid`; no more than five are kept |
| **Plan** `plan-<date>.md` | rows of work for 3-4 hours, with ticks; under the table - questions to you, do the tests catch errors, what was done differently | before each part of the work | done - `-success`, replaced by a new one - `-invalid` |
| **Quality** `<kind>-testing-quality-<date>.md` | the score by 16 criteria, errors in the code, past bugs | at the start of a work, at its end and when asked | does not change: a new measurement - a new file |

### When and which documents are created

During the work, in order. A script works out the names and the renames, the same way in any project: the date - the day
it was created, the second file of a day - with `-2`, a closed one - with `-success` (done) or `-invalid` (replaced,
interrupted).

**Example** - backend, work 1 started on 22.12, the paths from `docs/backend/`
([by folders](PROJECT-STRUCTURE.md#by-folders); [flat](PROJECT-STRUCTURE.md#flat) - from `docs/`):
```text
 install                  backend-testing.md                         main file, without works

 before the work starts   ../key-parts.md                            key parts - if there are none yet
                          project-issues-backend.md                  issues lists - empty so far
                          ../project-issues-common.md
                          backend-work-1-2026-12-22/                 folder of work 1

 step 0, analysis         backend-work-1-2026-12-22/
                            violations-2026-12-22.md                 violations report
                          backend-testing-quality-2026-12-22.md      quality "before"

 each part of the work    backend-work-1-2026-12-22/
                            plan-2026-12-22.md                       a plan for 3-4 hours
                            plan-2026-12-22-2.md                     the second plan of the day
 plan done                  plan-2026-12-22.md → plan-2026-12-22-success.md
 plan replaced by a new one plan-2026-12-23.md → plan-2026-12-23-invalid.md

 violations appeared      backend-work-1-2026-12-22/
 again                      violations-2026-12-24.md                 a new report
                            violations-2026-12-22.md → violations-2026-12-22-invalid.md

 work finished            backend-testing-quality-2026-12-30.md      quality "with rules"
                          backend-work-1-2026-12-22/ → backend-work-1-2026-12-22-success/

 a new work, and the last backend-work-1-2026-12-22/ → backend-work-1-2026-12-22-invalid/
 one is not finished      backend-work-2-2026-12-28/                 folder of work 2
```

It deletes only old violations reports: no more than five are kept. Plans are deleted only by the human, the rest - by
nobody.

Where each document is in the project - in `docs/documents.md`.

Terms - `docs/terms.md`: what business logic, a key part of the system and a main path are. Without them everyone counts
coverage in their own way.
