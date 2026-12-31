<!-- file version 2.2.0-dev.1 -->
# 🧪 How we measure test quality

English | [Русский](../ru/QUALITY.md)

Coverage shows which code the tests run, but does not say whether the tests are good. The quality measurement answers
three questions: did the tests get better, was the work worth it and what to do next.

This is a separate skill - `/tests-quality`: the flow calls it itself at the start and at the end of a work, but it can
also be run on its own, without a work - measure the tests now and compare with the last measurement.

**Example:**
```text
cd ~/code/my-project
claude
/tests-quality backend
```

## 16 criteria

Each one - from 1 to 10: 1-2 - bad, 5 - normal, 9-10 - a model. For each - one line "why", with numbers. The total - the
sum and the average. The average is what the report shows at the end of a work, as one number: "was 4.2 → now 7.4 of
10".

| # | Criterion | What it means |
|---|---|---|
| 1 | Structure | tests are in clear places, there are shared bases |
| 2 | Order | the same things are named and checked the same way |
| 3 | Run time | how long all the tests take |
| 4 | Clarity | a test shows what it checks and why it failed |
| 5 | Ease of change | a code change does not break dozens of tests for no reason |
| 6 | Ease of a new test | a new test is written in a ready structure |
| 7 | No empty tests | no tests that pass without checking anything |
| 8 | Real bugs | the tests found errors in the code, not only "green" |
| 9 | Stability | the result does not depend on the run, the order and the day |
| 10 | Honest result | a test failed - a red result |
| 11 | Close to real | the real application, database and rights; mocks only for external systems |
| 12 | Important checked | the main paths are checked from start to end |
| 13 | Security | rights and login are checked |
| 14 | Tests catch errors | a test notices when a small error is put into the code |
| 15 | Would catch past bugs | real past bugs would not get through |
| 16 | What next is clear | it can be handed to the team: what is covered, what is not, which bugs |

In detail, in plain words - [16 quality criteria](../../release/test-quality-criteria.md).

## Do the tests catch errors - criterion 14

This is mutation testing: we put small plausible errors into a copy of the code one at a time and run the tests.

**Example:**
```text
before: if (amount > limit)        after:  if (amount >= limit)       a boundary
before: total.subtract(discount)   after:  total.add(discount)        a sign
before: checkAccess(user)          after:  (no such line)             a dropped access check
```

- The errors - in the key parts with the importance critical ([KEY-PARTS.md](KEY-PARTS.md)): backend - 12, 2 in each of
  6 classes.
- **Caught** - at least one test failed that did not fail before the error.
- **Score** - the share of the caught ones: 12 of 12 - 10, 6 of 12 - 5.
- At the end of a work - two lists: the same errors as at the start (a comparison), and new ones - an agent that did not
  write the tests chooses them. The score - by the new ones: AI could write the tests already knowing the old places.
- We do not touch the working copy: everything - in a clone of the repository.

## Would they catch past bugs - criterion 15

We take up to 5 fixes of real past bugs in critical parts, temporarily bring the code back to how it was before the
fix, and see whether the tests catch it. No usable ones - we do not score the criterion, the reason - in the result.

## When we measure

- **At the start of a work** - the "before" point.
- **At the end of a work** - the "with rules" point: "before → after".
- **On its own, when asked** - "now" and a comparison with the last measurement (the example - at the start).
- **The "AI alone" score** - only when asked: what an "improve the tests" request without the rules would give. This is an
  estimate, not a measurement.

**It got worse** - the score is lower than it was → marked with ⚠, under the table - why, in "what to do next" - how to
get it back.

The result - a file per measurement: `docs/<kind>/<kind>-testing-quality-<date>.md`
([structure in the project](PROJECT-STRUCTURE.md)).

## Each kind has its own changes

- [backend](../../release/backend/backend-test-quality-method.md) - mutants in classes, metrics from git;
- [frontend](../../release/frontend/frontend-test-quality-method.md) - mutants in logic files and in the screen markup;
- [e2e](../../release/e2e/e2e-test-quality-method.md) - 6-12 breakages in the frontend, in the backend and where they
  meet; the environment is rebuilt after each one.

What came out on real projects - [tests-results.md](tests-results.md).
