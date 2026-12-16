---
name: tests-quality
description: Score the quality of the project's tests by 16 criteria - "before" and "with rules" (the "self" score - only on request), mutation testing, reverting fixes of past bugs; mark what got worse. What to write where - by a parameter: the result file, the flow of the test kind gives it. Use when asked to "rate the tests", "did the tests get better", "test quality", "mutation testing", or the flow says to measure quality. Invoked as /tests-quality <backend|e2e|frontend> <result file>.
---

# /tests-quality - test quality analysis

Parameters - the test kind (`backend`, `e2e` or `frontend`) and the path of the result file (key `QUALITY` in
`documents.md`); none - ask.

1. Find the method. The real location of the skill folder - `readlink -f <skill folder>`. The kit folder (`build/` or
   `release/` of the ai-test-manager repository, `docs/` of the project the kit is copied into) is two levels up, the
   method - `<kit folder>/<kind>-test-quality-method.md`, the scripts - `tools/` one level above the kit folder. Read
   the whole method and follow it, for the test kind from the parameter.
2. Take the start point from the project's main test file; none - ask. The end point - the current commit of the
   working branch.
3. Long runs (mutation testing, full builds) - as decided in the flow, "1. Before you start"; not decided - say how
   long it will take and wait for "yes". Runs - only in clones (`git clone --shared`), do not touch the working copy.
4. The result - into the file from the parameter, as the "Where to write" section of the method says. The list for
   the commit - only when asked.
