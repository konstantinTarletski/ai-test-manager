<!-- file version 2.2.0-dev.1 -->
# 🤖 Opinions of the AI sessions

English | [Русский](../../ru/frontend-tests-results-v2.0/ai-sessions.md)

← [How it was tested and what came out](README.md)

## 🤖 Opinion of the first AI session

_Opus 5.5; a frontend on Angular, about 35,000 lines of own code; complexity above medium: two roles, five rights of the
official, about 20 kinds of warehouse records, each with its own form by the kind of warehouse (108 settings files), the
client's component library._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 0, no runner | 1459 |
| Coverage: overall / logic / key parts | 0% | 98.9 / 99.5 / 99.0% |
| Components with logic that have a test | 0 of 68 | 68 of 68 |
| Errors in the code caught | - | 12 of 12 (with the rules - 9) |
| Reverted fixes of past bugs caught | - | 5 of 5 (with the rules - 2) |
| Random errors the tests did not know, caught | - | 29 of 44; after that the gaps were closed, not measured again |
| Test quality, of 10 | - | 8.0, measured before the improvements |

### 💬 Opinion

✅ **Yes, it was worth it.** By the rules a test opens the real screen and does what the user does. Such tests pin 25 of the
28 issues found in the application, and not one was fixed silently. The weak place is the coverage norms: on the frontend
they are met almost by themselves and do not say whether the tests are good.

✔️ **What helps:**
- **Child components are real, only the requests are fake.** One test of a screen checks its parts too, and how they work
  together. A shared helper opens the screen with one call, so a new test is a few lines.
- **Form settings - every one.** All 108 settings files are checked by one set of tests: which fields there are, which
  are required, which are read only. Without this item I would have taken a couple of record kinds as an example.
- **Key parts, critical first.** The order of the screens was decided before the start, I did not have to choose myself.
- **"The test pins how it works now; a bug goes to the issues list".** At night, without the human, this removes the main
  question: to fix or not.
- **The line-by-line coverage report as a working tool.** As a norm it is weak, but as a list of "what I have not opened
  yet" it is very useful.
- **Errors in the code and reverting past bugs.** The most useful part. At a coverage of 98.8% the tests missed 3 errors
  of 12 and 3 past bugs of 5. Without this step I would have honestly written "all done".

❌ **What gets in the way or is missing:**
- **The score is given by the one who wrote the tests.** The errors, the past bugs and the stability are measured by runs,
  they can be trusted. The eights for clarity and ease of change are my opinion of my own work. The measurement is better
  given to a new session.

💸 **Cost** - about 600 lines of documents for 10.4 thousand lines of tests and helpers, that is one line of documents for
17 lines of tests; another 4.7 thousand lines are test data in `.json`. The measurement with the improvements took about
2.8 h of 5.1 - more than writing all the tests. It was worth it: without it the gaps would have stayed invisible.

🏁 **Bottom line:** the rules work for the frontend too: in one evening from scratch, almost without the human.

## 🤖 Opinion of the second AI session

_Opus 5.5; a frontend on React 19, about 21,000 lines of own code; complexity above medium: one application is built into
three (client, official, external official), two subject areas, roles and rights, form fields - by settings from the
database, all texts come from the backend. There were tests, but few. The rules - already with the fixes after the first
session._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 106 | 1196 |
| Coverage: overall / logic / key parts | 7.8 / 15.6 / 7.1% | 96.8 / 98.9 / 97.5% |
| Key part files at the norm of 80% | 8 of 217 | 217 of 217 |
| Components with logic that have a test | 1 of 113 | 111 of 113 |
| Errors of the last step caught | - | 405 of 461; the other 56 the user will not notice or jsdom does not see them |
| Errors in the code caught (measurement) | 1 of 12 | 11 of 12 |
| Reverted fixes of past bugs caught (measurement) | 0 of 5 | 3 of 5 (taken before the tests of the last step) |
| Test quality, of 10 | 4.0 | 8.5 (measured after the last step) |

### 💬 Opinion

✅ **Yes, it was worth it.** The tests found 39 issues in the application, 5 of them high: four save wrong data or give a
report for the wrong period, one more is sending twice. Six issues are regressions of an unfinished technology update.
Not one was fixed silently. The whole work is about 3.3 h in one evening, almost without the human.

🔁 **What was fixed after the first session - how it worked:**
- **The list "what every screen has"** (`release/frontend/frontend-test-rules.md → 5.6`) - works. The tests caught 21 of 27
  errors on the screens (the links at the top, "please wait", sending twice, a request error) on the very first run; the
  first session - 2 of 30. The last step closed the rest.
- **Past bugs - from the git history, revert each one** (the last step, criterion 15) - works. It found 78 fixes that are
  still in the code; the tests of steps 1-4 caught 43 of 71. After the improvements - 72 of 78, another 6 change nothing
  today.
- **Long runs - the decision before the human leaves** - works: the last step and the measurement ran at night, nobody
  waited for a "yes".
- **Backend answers - by the code of the backend** (`4.2`) - works: I took the names and types of the fields from the
  backend classes, not from my head.
- **Errors in the markup too** - in React the markup is in the same file as the logic, the draw hit it by itself.
- **Five past bugs for the measurement - drawn before the tests of the last step** - an honest point: 3 of 5.
- **Numbers in one place** - the rule is clear; I still repeated the result in two READMEs of the project, out of habit.
- **Not fixed - and it happened again:** the score is given by the one who wrote the tests (8.5 is partly my opinion of my
  own work).

✔️ **What helps:**
- **The last step.** The most useful part. At a coverage of 96.5% the tests of steps 1-4 missed every fourth random error
  (91 of 356).
- **The norm of 80% for every key part file.** 217 files - not one screen was left without a test; an average percentage
  does not guarantee that.
- **First the old tests in order, then the new ones.** The shared helpers appeared at step 1, from then on a screen opens
  with one line.
- **Differences from the rules - into the main file.** The project has no Testing Library, and new packages may not be
  installed: helpers with the same names, the difference is written down, not hidden.
- **"The test pins how it works now; a bug goes to the issues list".** At night it removes the question "to fix or not".

💸 **Cost** - about 720 lines of documents (480 of them are the issues list) for 11 thousand lines of tests and helpers,
that is one line of documents for 15 lines of tests; another 760 lines are test data in `.json`. The last step and the
measurement - about 1.7 h of 3.3, more than steps 1-4 (about 1.4 h). It was worth it: without them every fourth error
would have gone unnoticed.

🏁 **Bottom line:** the fixes after the first session worked: at night nothing waited for a "yes", and the tests now catch
the errors on the screens and the past bugs far more often on the first try.

## 🤖 Opinion of the third AI session

_Opus 5.5; a frontend on React 19 (Vite, Jest, Redux), about 38,000 lines of own code; complexity above medium: one
application is built into two (client and official), more than a dozen kinds of accounting records, transports, reports of
points of sale, guarantees, roles and rights; the texts come from the backend; in the fields of the client's component
library the label is not linked to the field. There were tests, but 151 of 369 were disabled (on Enzyme, which React 19
does not support), 22 were failing._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 369: 218 were run, 22 of them failing | 1413, all are run and green |
| Coverage: overall / logic / key parts | 21.7 / 34.9 / 19.9% | 92.6 / 97.1 / 93.8% |
| Key part files at the norm of 80% | 30 of 466 | 461 of 461; 5 files of code that is not called anywhere are excluded and written into the issues |
| Components with logic that have a test | 43 of 248 | 238 of 248 |
| Errors of the last step caught | - | 28 of 50 by the tests of steps 1-4, 47 of 50 after the tests of the step; the other 3 cannot be caught |
| Errors in the code caught (measurement) | 3 of 12 | 8 of 12; the repeated measurement - 10 of 12 new ones |
| Reverted fixes of past bugs caught (measurement) | 0 of 5 | 7 of 10; the repeated measurement - 3 of 5 new ones |
| Test quality, of 10 | 3.3 | 7.6; the repeated measurement - 7.9 |

### 💬 Opinion

✅ **Yes, it was worth it.** The issues list has 26 (2 high, 7 medium), the tests found 23 of them: for example, a changed
e-mail address in the notification settings is not saved. Not a single line of the application code was changed. The whole
work is about 7.3 h of AI.

🔁 **What was fixed - how it worked:**
- **Installing the kit by a skill** - works: I installed the kit myself in 6 minutes, two questions; the copy has no links
  to the kit repository.
- **The human leaves - all questions at once, one permission per question** - works: 2 minutes after "I am leaving" - four
  questions, each with a recommended option; no new permissions were needed on the way.
- **The list "what every screen has"** (`release/frontend/frontend-test-rules.md → 5.6`) - works: the tests of steps 1-4
  caught all the errors of the last step that are common to the screens, 5 of 5.
- **The kit scripts for JavaScript** - work: coverage, metrics from git and mutants on Jest - without workarounds of my
  own; `frontend-coverage.py --files` led steps 3 and 4.
- **How many tests to run for each error is decided by AI** - works: 50 errors, all tests for each, about 35 minutes in the
  background.
- **The texts come from the backend → there is no translation test in the frontend** (`5.5`) - works: I did not have to ask
  for an exception.
- **Not fixed - and it happened again:** the score is given by the one who wrote the tests (7.9 is partly my opinion of my
  own work).

✔️ **What helps:**
- **The norm of 80% for every key part file.** At an overall coverage of 89%, 62 files were still below the norm - small
  places on many screens. The tests for them found another 5 issues, 3 of them medium: adding a coefficient breaks the
  page, an inspection of a transport is sent without a confirmation. An average percentage would have hidden them.
- **The last step.** At a coverage of 89% the tests of steps 1-4 missed 22 errors of 50 - almost every second one.
- **First the old tests in order.** The disabled tests were rewritten on shared helpers with a real store and a fake
  backend; from then on a screen opens with two lines, a new test of a screen needs no setup of its own.
- **`frontend-coverage.py --files`** - a ready list of "what next" for steps 3 and 4: by it I cut the plans and saw when a
  step was done.
- **Ten runs, five in random order** (criterion 9), found 3 tests that passed only after a neighbouring one.

💸 **Cost** - about 680 lines of documents (344 of them are the issues list) for 13.3 thousand lines of tests and helpers,
that is one line of documents for 20 lines of tests; another 700 lines or so are the lists of errors and the settings of
the kit scripts in `.json`. The last step and two measurements - about 2.3 h of 7.3, steps 1-4 - about 4.6 h. It was worth
it: without the last step almost every second error would have gone unnoticed, without the norm per file - 5 issues.

🏁 **Bottom line:** the rules work on the third project too: from tests almost half of which were disabled - 1413 by the
rules, 26 issues in the list, the application code not touched.
