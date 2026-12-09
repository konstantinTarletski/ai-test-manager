---
name: tests-quality
description: Score the quality of a project's tests by 16 criteria - start / AI alone / with the rules, mutation testing, reverted fixes of past bugs; the result goes into <kind>/results/test-quality.md of the ai-test-manager repository and into docs/tests/<kind>-testing-quality.md of the project's AI part. Use when asked to "score the tests", "did the tests get better", "test quality", "mutation testing". Invoked as /tests-quality <backend|e2e|frontend>.
---

# /tests-quality - test quality analysis

The parameter - the kind of tests: `backend`, `e2e` or `frontend`; no parameter - ask.

1. Find the method. The skill folder is usually linked; the real location - `readlink -f <skill folder>`. The language
   folder (`ru/` or `en/`) is two levels up, the method - `<language folder>/quality/method.md`, the scripts - `tools/`
   at the root of the repository. Read the whole method and follow it, for the kind of tests from the parameter.
2. Take the start point from the project's main test file; not there - ask. The end point - the current commit of the
   working branch.
3. Before heavy runs (mutation testing, full builds) - say how long it will take and wait for "yes". Runs - only in
   clones (`git clone --shared`), do not touch the working copy.
4. The result - where the "Where to write" section of the method says. The list of files to commit - only when asked.
