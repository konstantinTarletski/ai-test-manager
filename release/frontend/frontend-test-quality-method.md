<!-- file version 2.2.0-dev.1 -->
# 🧪 Frontend tests - quality analysis: method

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
| 1 | Structure | tests are in clear places, there are shared bases: base classes, page classes, helpers | `frontend-testmetrics.py`: a test next to its file, in the same folder; the share of logic files with a test; shared helpers: fake services, rendering with shared settings |
| 2 | Order | the same things are named and checked the same way, no copies of files and data | `frontend-testmetrics.py`: one naming scheme (what we test -> the case and the result); copies of fake services and data; disabled tests (`skip`, `only`) |
| 3 | Run time | how long all the tests take | the whole suite with coverage by the command from the main file; the frontend build - separately |
| 4 | Clarity | a test shows what it checks and why it failed | a sample of 20-30 tests per point: the name names the case and the result; failed - it is clear what is wrong |
| 5 | Ease of change | a code change does not break dozens of tests for no reason | `frontend-testmetrics.py`: the share of component tests through inner fields and methods against checks of what is on the screen; the share of finding elements by role and label against CSS |
| 6 | Ease of a new test | a new test is written in a ready structure, without long setup | ready helpers for rendering and fake services; a new test needs no setup of its own; the "how tests are written" section in the main file |
| 7 | No empty tests | no tests that pass without checking anything | `frontend-testmetrics.py`: tests without a check and only with "the component was created" or "not empty" |
| 8 | Real bugs | the tests found errors in the code, not only "green" | the project issues list: how many real frontend bugs, how many with a "Tests:" line; none fixed silently |
| 9 | Stability | the result does not depend on the run, the order and the day | the whole suite 10 times in a row and in random order (**example:** Vitest - `sequence.shuffle`); real pauses, timers and the current time without a fake |
| 10 | Honest result | a test failed - a red result: of the build or of the run | the test command exits with an error if a test failed; disabled and skipped tests |
| 11 | Close to real | the real application, database and access rights; mocks only for external systems | component tests through rendering, with real child components and translations; fake - only the request services and external things |
| 12 | Important checked | the main paths are checked from start to end - as a chain of calls or through the screens | the screens of the main paths from `KEY-PARTS` (keys - `documents.md`; how to make it - skill [`/tests-key-parts`](../skills/tests-key-parts/SKILL.md)): how many forms and field checks of critical paths are checked by a component test |
| 13 | Security | access rights and login are checked | permissions on the screen: what a role does not see and cannot click; route guards and the login interceptor |
| 14 | Tests catch errors | a test notices when a small error is put into the code | mutation testing, below |
| 15 | Would catch past bugs | real past bugs would not get through | reverted fixes, below |
| 16 | What next is clear | it can be handed to the team: what is covered, what is not, which bugs | the main file, issues with a "Tests:" line and a fix, key parts |

CI is not part of the score.

## Metrics from git

```text
python3 -I <docs>/tools/frontend-testmetrics.py <repo> <commit> [<code folder>] --dump <file.json>
```

The script - `<docs>/tools/frontend-testmetrics.py`.
Reads straight from git, without checkout: test files and test blocks, tests without a check and only with "it is
there", disabled tests, name schemes, copies of tests and data, code files with a test of their own, shared helpers,
finding elements by role and text against CSS, inner fields of components, real pauses and faked time.

## Mutation testing - criterion 14

- **What:** 12 mutants - small plausible errors - in 6 key files, 2 per file: logic and components of the parts with
  importance critical from `KEY-PARTS`. The file - the same at both points; not enough of them - it is enough that
  the place of the error (the `from` text) is the same. At the point "with rules" - also a new list: the flow,
  "4. Checking quality".
- **Which mutants:** a boundary (`>` -> `>=`), a reversed display or availability condition, a dropped field or access
  check, a wrong field in a request to the backend, a dropped filter. A mutant must build: `NOT MEASURED` in the
  output of the script - fix the mutant and run it again. Mutants also in the screen markup (template, JSX), not only in the
  logic; some drawn at random: by a script from the code, with a fixed seed.
- **Where to write it:** into the config `tools/mutation-check/<repo>.json` in the place where you keep the project
  documentation: the test command, the folder with the results - JUnit XML or the Jest report in JSON (**example:**
  Vitest - the `junit` report, Jest - `npx jest --json --outputFile=<folder>/results.json`, no packages) and the list
  of mutants (`id`, `file`, `from` - the exact text, `to`, `what`).
- **How to run:** a clone for each point (`git clone --shared <repo> <dir>`, `git -C <dir> checkout <commit>`), in the
  clone - `npm ci`; do not touch the working copy:

  ```text
  python3 -I <docs>/tools/mutation-check.py <config.json> <clone> <suite> [<id>,<id>...]
  ```

- The script - `<docs>/tools/mutation-check.py` (`<docs>` - the folder with `documents.md`), how to use it - at its start.
  Mutants - by hand, with this script, with any framework and runner.
- **After a plan** (flow, "3.4") - the same script and config: the suite `plan` - only the tests of the plan
  (**example:** `npx jest --json --outputFile=<folder>/results.json order.test.tsx`), the errors - with their own `id`. The clone - one for the
  whole work, `npm ci` - once; the script itself puts it on the commit of the working copy and brings over what is not
  committed:

  ```text
  python3 -I <docs>/tools/mutation-check.py <config.json> <clone> plan <id>,<id> --from=<working copy> --minutes=15
  ```

- **Caught** - at least one test failed that did not fail in the base run.
- **Score:** the share caught, roughly a tenth of the percentage: 12 of 12 - 10, 10 of 12 - 8, 6 of 12 - 5, 2 of 12 - 2.

## Reverted fixes of past bugs - criterion 15

- Up to 5 fixes of past frontend bugs that the user saw, in the critical parts from `KEY-PARTS`. Where to look and how
  to pick - AI decides (example: the git history before the start point - a ticket key, "fix", "viga"). A fix fits if
  it can be reverted by one change in the current code. No usable ones -> do not search for long, the criterion is not
  scored, the reason goes into the result.
- The revert is written as a mutant (`B1`-`B5`) into the same config, the run is the same.
- The score - the same way, by the share caught.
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
