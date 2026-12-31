<!-- file version 2.2.0-dev.1 -->
# ⚠️ Rule violations: how AI finds them

English | [Русский](../ru/VIOLATIONS.md)

AI checks the existing tests against every item of the rules of its kind - `<kind>-test-rules.md` - and writes a report:
what does not follow the rules, where, whether it can be fixed and how long it takes.

This is a separate skill - `/tests-violations`: the flow calls it itself, but it can also be run on its own, without a
work - check the tests by the rules and write the report into the file you name.

**Example:**
```text
cd ~/code/my-project
claude
/tests-violations backend docs/backend/violations-check.md
```

## What is in the report

A table by every item of the rules, no empty cells.

**Example:**
```text
| Goal item                                 | Violations                 | Where   | Reachable               | Time with AI, h | Why, recommendation           | Checked     |
|-------------------------------------------|----------------------------|---------|-------------------------|-----------------|-------------------------------|-------------|
| RULES → 2. General → 2.5                  | 0                          | -       | -                       | 0               | -                             | 2026-12-22  |
| RULES → 3. Architecture → Test code → 3.1 | 3                          | A, B, C | yes                     | 1               | -                             | 2026-12-22  |
| RULES → 1. Coverage → 1.1                 | 50% against a norm of 60%, | X, Y    | yes, without the copied | 0               | 3000 lines are third-party    | 2026-12-22  |
|                                           | 1700 lines missing         |         | libraries               |                 | libraries; count without them |             |
| RULES → 1. Coverage → 1.2                 | -                          | -       | -                       | -               | -                             | not checked |
```

- **Goal item** - by its full address in the rules.
- **Violations** - a number; `0` with a date - checked, no violations. For coverage - how much there is now, against
  which norm and how much is missing.
- **Where** - the tests with violations; for coverage - the classes with the most uncovered code.
- **Reachable** - whether the goal can be reached: yes, no or yes with a condition.
- **Time with AI** - how many hours of AI work it takes to remove all violations of the item.
- **Why, recommendation** - not reachable or with a condition → why and what it suggests: how far to lower the norm or
  what to do.
- **Checked** - the date of the check; not looked at - "not checked".

## When it is made

- **Step 0** - the first report, before any changes: by it we agree on the goals and count the hours.
- **Violations appeared again** - a new report, the old one gets `-invalid`, "Replaced by ...".
- **No violations left** - the report gets `-invalid`, "Violations closed <date>".
- In the middle of step 1 we do not make a new report: the progress is seen from the plan. No tests yet - there is no
  report.
- No more than five are kept: the script deletes the oldest ones.

It is in the work folder: `docs/<kind>/<kind>-work-<N>-<date>/violations-<date>.md`
([structure in the project](PROJECT-STRUCTURE.md)). Coverage and missing tests after step 0 - in the main file, not
here.

## Rules of the kinds

- [backend](../../release/backend/backend-test-rules.md);
- [frontend](../../release/frontend/frontend-test-rules.md);
- [e2e](../../release/e2e/e2e-test-rules.md).
