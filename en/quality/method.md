# 🧪 Test quality analysis - the method

Coverage shows which code the tests run, but does not say whether the tests are good. This analysis answers three
questions: did the tests get better, was the work worth it and what to do next. Backend results -
[../backend/results/test-quality.md](../backend/results/test-quality.md).

## Three points

- **start** - the commit where the test work started;
- **AI alone** - an estimate, not a measurement: what an "improve the tests" request without the rules would give;
- **with the rules** - the commit now.

Both points are commits from git. The start one is taken from the project's main test file; not there - we ask.

"AI alone" is scored from "start": 1-2 points higher where AI manages without the rules too (clarity, ease of a new
test, empty tests, bugs found and "what next" - not above 3). Where things are usually left alone without the rules,
"AI alone" is not above "start": structure, order, run time, build honesty, close to real. The reason: without the
rules AI adds tests where coverage is easy to raise, leaves old weak and disabled tests alone, fixes a bug it finds in
the code without a trace, keeps the result in the conversation.

## Scale

From 1 to 10: 1-2 bad, 5 normal, 9-10 a model. For each criterion - one "why" line with numbers. The total - the sum
and the average.

## 16 criteria

| # | Criterion | What it means | Where the numbers come from |
|---|---|---|---|
| 1 | Structure | tests are in clear places, there are shared base classes and helpers | `testmetrics.py`: share of tests in the package of their class, base classes; reading |
| 2 | Order | the same things are named and checked the same way, no copies of files and data | `testmetrics.py`: share of the main name scheme, copies of resources and test bodies, disabled tests |
| 3 | Run time | how long all the tests take | the time of the test job in CI, a full local build |
| 4 | Clarity | a test shows what it checks and why it failed | a sample of 20-30 tests per point: the name names the method, the case and the result; the check is clear |
| 5 | Ease of change | a code change does not break dozens of tests for no reason | `testmetrics.py`: share of unit tests with call checks (`verify`); shared data for many classes; copies |
| 6 | Ease of a new test | a new test is written in a ready structure, without long setup | `testmetrics.py`: median of setup lines; base classes; the section "How the tests are written here" in the main file |
| 7 | No empty tests | no tests that pass without checking anything | `testmetrics.py`: tests without a check and with only "not null" or "answer 200"; found and fixed |
| 8 | Real bugs | the tests found errors in the code, not only "green" | the project issues list: how many real bugs, how many about access rights and data; none fixed silently |
| 9 | Stability | the result does not depend on the run, the order and the day | repeated runs, random order, calls of the current time, skipped tests |
| 10 | Build honesty | a test failed - the build failed | `ignoreFailures` and the like, how many failing and skipped tests hid behind a green build, what runs in CI |
| 11 | Close to real | the real application, database and access rights; mocks only for external systems | how the integration tests start; `testmetrics.py`: mocks of own beans in integration tests |
| 12 | Important checked | the main paths are checked as a chain from start to end | the main paths from the project's `key-parts.md` (how to make it - [key-parts-flow.md](../backend/key-parts-flow.md)): how many are checked as a chain |
| 13 | Security | access rights and login are checked | security check findings that have a test; access rights tests |
| 14 | Tests catch errors | a test notices when a small error is put into the code | mutation testing, below |
| 15 | Real past bugs | real past bugs would not get through | reverted fixes, below |
| 16 | What next is clear | it can be handed to the team: what is covered, what is not, which bugs | the main file, issues with a "Tests:" line and a fix, key parts |

## Metrics from git

```text
python3 -I <ai-test-manager>/tools/testmetrics.py <repo> <commit> --dump <file.json>
```

The script - [tools/testmetrics.py](../../tools/testmetrics.py).
Reads straight from git, without checkout: the number of tests, checks, empty tests, name schemes, copies, `verify`,
mocks in integration tests, setup lines, base classes. The paths (`/src/test/`, `/src/integrationTest/`) are for Java
and Gradle; for another project fix the patterns at the start of the file.

## Mutation testing - criterion 14

- **What:** 12 mutants - small plausible errors - in 6 key classes, 2 per class. The classes - from the project's
  `key-parts.md`, the parts with importance critical. The class must be the same at both points, otherwise the
  comparison is not fair.
- **Which mutants:** a boundary (`>` → `>=`), a sign (`subtract` → `add`), a reversed condition, a dropped access
  check, a dropped term or filter. A mutant must compile.
- **Where to write it:** into the config `tools/mutation-check/<repo>.json` of the project's AI part: the commands of
  the test suites and the list of mutants (`id`, `file`, `from` - the exact text, `to`, `what`).
- **How to run:** a clone for each point (`git clone --shared <repo> <dir>`, `git -C <dir> checkout <commit>`), do not
  touch the working copy. First the fast suite (the unit tests of the modules), for the survivors - all the tests,
  with the integration ones:

  ```text
  python3 -I <ai-test-manager>/tools/mutation-check.py <config.json> <clone> <suite> [<id>,<id>...]
  ```

- The script - [tools/mutation-check.py](../../tools/mutation-check.py), how to use it - at its start.
- **Caught** - at least one test failed that did not fail in the base run.
- **Score:** the share caught, roughly a tenth of the percentage: 12 of 12 - 10, 10 of 12 - 8, 6 of 12 - 5, 2 of 12 - 2.

## Reverted fixes of past bugs - criterion 15

- 5 fixes of past bugs from the git history before the start point: a ticket key, "fix", "viga", NPE. Better in key
  parts. A fix fits if it can be reverted by one change in the current code.
- The revert is written as a mutant (`B1`-`B5`) into the same config, the run is the same.
- The score - the same way, by the share caught.

## Where to write

- The overall result without project names - `<kind>/results/test-quality.md` (backend -
  [../backend/results/test-quality.md](../backend/results/test-quality.md)), the short result - in
  `<kind>/results/README.md`.
- Per project - `docs/tests/backend-testing-quality.md` of the project's AI part, in English: a table with "why" for
  each criterion and "what to do next".

## E2e and frontend

The same 16 criteria and scale, measured differently. Mutation testing of the frontend - Stryker. How to measure e2e -
we will add when we start.
