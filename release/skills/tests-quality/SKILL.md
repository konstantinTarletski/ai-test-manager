---
name: tests-quality
description: Score the quality of the project's tests by 16 criteria - in a work "before" and "with rules" (the "self" score - only on request), separately, without a work - "now" and a comparison with the previous measurement; mutation testing, reverting fixes of past bugs; mark what got worse. A file per measurement, the header has the file version of the method. What to write where - by a parameter: the result file; in a work the flow of the test kind gives it, without it - a new file by documents.md. Use when asked to "rate the tests", "did the tests get better", "test quality", "measure the quality again", "mutation testing", or the flow says to measure quality. Invoked as /tests-quality <backend|e2e|frontend> [<result file>].
---
<!-- file version 2.2.0-dev.1 -->

# /tests-quality - test quality analysis

Parameters - the test kind (`backend`, `e2e` or `frontend`) and the path of the result file; no kind - ask. `<docs>` -
two levels above the real skill folder (`readlink -f <skill folder>`).

`<part docs>` - `<docs>/<kind>/` or `<docs>` itself: where `<kind>-test-flow.md` lies.

No file - a new one: the path `QUALITY` from `<docs>/documents.md`, the name -
`python3 -I <docs>/tools/test-docs.py name <QUALITY>`. One file - one measurement: past measurements are not
rewritten.

**Scripts** - not a ready tool but an idea: they show what we want to get. We tried to make them work at once, but before
the first run in a project AI reads the script and fits it to the project: paths, names, the build. What it fixed - a
line in the main file. `WARNING`, `ERROR`, `NOT MEASURED` in the output or an exit code that is not 0 -> we do not trust
the result: AI finds the cause, fixes it and runs again.

1. Find the method: `<part docs>/<kind>-test-quality-method.md`, the scripts - `<docs>/tools/`. Read the whole
   method and follow it, for the test kind from the parameter.
2. The points of the measurement:
   - in a work - the start point from its section in the main file ("Before -> after", "Started"), the end point - the
     current commit of the working branch;
   - outside a work - only the current commit; the previous measurement - the last quality file of this kind, its
     numbers - for the comparison.

   Not clear which work or where the start point is - ask.
3. Long runs (mutation testing, full builds) - as decided in the flow, "1. Before you start"; not decided - say how
   long it will take and wait for "yes". Runs - only in clones (`git clone --shared`), do not touch the working copy.
4. The result - into the file, as the "Where to write" section of the method says; the file version of the method -
   the number at its start. The list for the commit - only when asked.
