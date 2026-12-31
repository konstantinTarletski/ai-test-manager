<!-- file version 2.2.0-dev.1 -->
# 🧪 E2e tests - quality analysis: method

Coverage shows which code the tests run, but does not say whether the tests are good. This analysis answers three
questions: did the tests get better, was the work worth it and what to do next. The criteria in plain words, for
people - [test-quality-criteria.md](../test-quality-criteria.md).

## Points

- **before** - the commit where the test work started;
- **with rules** - the commit now.

Both points are commits from git. The start one is taken from the project's main test file; not there - we ask.

**Self** - only on request: an estimate, not a measurement, of what an "improve the tests" request without the rules
would give. By default it is neither in the table nor in the result. "Self" is scored from "before": a score 1-2
higher where AI manages without the rules too (clarity, ease of a new test, empty tests, bugs found and "what next" -
not above 3). Where things are usually left alone without the rules, "self" is not above "before": structure, order,
time, honest result, close to real. The reason: without the rules AI adds tests where coverage is easy to raise,
leaves old weak and disabled tests alone, fixes a bug it finds in the code without a trace, keeps the result in the
conversation.

## Scale

From 1 to 10: 1-2 - bad, 5 - normal, 9-10 - a model. For each criterion - one "why" line with numbers. The result -
the sum and the average.

**Got worse** (the "with rules" score is lower than "before") -> highlight it, so that it does not get lost in the
table:
- in the criterion row - ⚠ before the scores (`⚠ 6 / 5`);
- under the table - "Worse than before:" and for each such criterion one line: the scores and why;
- in "what to do next" - an item on how to get it back.

## 16 criteria

| # | Criterion | What it means | Where the numbers come from |
|---|---|---|---|
| 1 | Structure | tests are in clear places, there are shared bases: base classes, page classes, helpers | for every screen of the main paths - a page class (Page Object): elements and actions are there, the tests have no selectors; login - once per run, tests take a ready session |
| 2 | Order | the same things are named and checked the same way, no copies of files and data | test names - by path and result; repeated steps - in page classes and helpers, not as copies; disabled tests (`skip`, `fixme`) |
| 3 | Run time | how long all the tests take | the whole suite on the own environment (`RULES -> 4a. Own environment`); starting the environment - separately: whether it is one command and how long it takes |
| 4 | Clarity | a test shows what it checks and why it failed | a sample of 10-20 tests per point: the name names the path and the result, the steps are marked (`test.step`); failed - there is a screenshot, a video and a trace |
| 5 | Ease of change | a code change does not break dozens of tests for no reason | the share of locators by role and label (`getByRole`, `getByLabel`) against CSS and XPath; elements only in page classes - a screen change changes one class |
| 6 | Ease of a new test | a new test is written in a ready structure, without long setup | login and data - by ready helpers, data - through the API; a new test needs no setup of its own |
| 7 | No empty tests | no tests that pass without checking anything | tests without a check of the result on the screen: only navigation and clicks |
| 8 | Real bugs | the tests found errors in the code, not only "green" | the project issues list: how many issues have a "Tests:" line that points to an e2e test |
| 9 | Stability | the result does not depend on the run, the order and the day | the whole suite 10 times in a row, in parallel in several workers, without retries (`--repeat-each=10`, `--fully-parallel`, `--workers`, `--retries=0`): Playwright has no random order, the parallel run changes the order; a test needs a new environment (one-time data) - 10 full runs with the environment from scratch; hard pauses (`waitForTimeout`) |
| 10 | Honest result | a test failed - a red result: of the build or of the run | retries that hide a failure (`retries` without `--fail-on-flaky-tests`); `skip` and `fixme` without a reason |
| 11 | Close to real | the real application, database and access rights; mocks only for external systems | the environment from scratch with one command; real frontend, backend, database and login; project data (`SEED`); mocks only for external systems |
| 12 | Important checked | the main paths are checked from start to end - as a chain of calls or through the screens | the main paths from `KEY-PARTS`: how many are walked from start to end; branches that backend tests already check are not repeated |
| 13 | Security | access rights and login are checked | login and roles through the screens: someone else's data is not visible, what is not allowed does not open |
| 14 | Tests catch errors | a test notices when a small error is put into the code | breakages on critical paths, below |
| 15 | Would catch past bugs | real past bugs would not get through | reverted fixes, below |
| 16 | What next is clear | it can be handed to the team: what is covered, what is not, which bugs | the main file, issues with a "Tests:" line, main paths: which are walked, which are not |

CI is not part of the score.

## Breakages - criterion 14

- **What:** 6-12 breakages on critical paths from `KEY-PARTS`, in three places: in the frontend (a display condition,
  a field check), in the backend (a boundary, an access check), where they meet (a field name in the response, an
  error code). At the point "with rules" - also a new list: the flow, "4. Checking quality".
- **How to run:** a clone for each point, do not touch the working copy. One breakage at a time: put it in -> rebuild
  the environment (`STAND`) -> the whole suite -> remove the breakage. The script `mutation-check.py` so far handles
  only Gradle suites - e2e is run by hand.
- **Caught** - at least one test failed that did not fail in the base run.
- **Score:** the share caught, roughly a tenth of the percentage: 12 of 12 - 10, 10 of 12 - 8, 6 of 12 - 5, 2 of 12 - 2.

## Reverted fixes of past bugs - criterion 15

- Up to 5 fixes of past bugs that the user saw, on the critical paths from `KEY-PARTS`. Where to look and how to
  pick - AI decides (example: the git history before the start point; the bug - on the screen, in the frontend or in the
  backend). A fix fits if it can be reverted by one change in the current code. No usable ones -> do not search for
  long, the criterion is not scored, the reason goes into the result.
- The run - as for breakages: revert -> rebuild the environment -> the whole suite. The score - the same way, by the
  share caught.
- The last step of the flow reverts past fixes and adds tests for them -> after it the check shows nothing. How
  to keep the check honest - AI decides and writes into the result how it did it (example: run 5 drawn at random at
  the start of the last step, before the new tests).

## Where to write

- The first line of the file - `<!-- file version <number> -->`, the number - at the start of this method.
- The file passed to the skill `/tests-quality`, in English; one file - one measurement. In a work the file is given
  by the flow of the test kind, a separate measurement - a new file, the name - by `QUALITY` in `documents.md`.
- Header:
  - the date of the measurement;
  - the file version of this method - the number at its start;
  - the work - number and folder, or "outside a work";
  - the previous measurement - a link.
- Columns:
  - the measurement at the start of a work - "Start";
  - the final measurement of a work - "Start" and "With the rules";
  - outside a work - "Now" and the numbers of the previous measurement; another version of the method - say that
    the difference may come from the method;
  - the "self" score - only on request, one more column.
- Then - a table with "why" for each criterion, "Worse than before:" if there is any, and "what to do next".
