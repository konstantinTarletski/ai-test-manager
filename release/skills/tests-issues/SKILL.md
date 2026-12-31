---
name: tests-issues
description: Project issues list - bugs found by the tests and by code checks, and tests to delete; by criticality, the most critical on top, with the risk and the hours to fix (AI pure coding). What to write where - by parameters: the issues file of the part and the common file for issues of several parts; the flow of the test kind gives them. Use when a test found a bug, a code check finding is confirmed, a test is marked for deletion, or when asked to "write down the issue", "issues list". Invoked as /tests-issues <part file> <common file>.
---
<!-- file version 2.2.0-dev.1 -->

# /tests-issues - project issues list

Parameters - the path of the part's issues file and of the common file (keys `ISSUES` and `ISSUES-COMMON` in
`documents.md`); none - ask. When to write down - by the flow of the test kind; here - how to keep the document
itself.

- An issue of one part -> into the part's file; of several parts or of the project documentation itself -> into the
  common file.
- Whether the code may be changed - see the main file ("Agreements"); by default - **not at all**. Allowed - each
  issue is fixed by a separate task.
- Creating the file - by the flow of the test kind ("0. Documents -> 0.4"); no open ones -> in "Open" - "None found,
  checked <YYYY-MM-DD>".
- Order and tables - only by the script, after every edit of the file:
  `python3 -I <docs>/tools/test-docs.py issues <file>` - it puts the issues in order of criticality, the most
  critical on top, and rebuilds the two tables under "Open": a summary by criticality and the list. `<docs>` - two
  levels above the real skill folder (`readlink -f`).

**Scripts** - not a ready tool but an idea: they show what we want to get. We tried to make them work at once, but before
the first run in a project AI reads the script and fits it to the project: paths, names, the build. What it fixed - a
line in the main file. `WARNING`, `ERROR`, `NOT MEASURED` in the output or an exit code that is not 0 -> we do not trust
the result: AI finds the cause, fixes it and runs again.

## File - in order

The first line - `<!-- file version <number> -->`: the number from the same line at the start of this skill; the file
was edited by the skill - update it.

1. The title and a line: whose issues these are. In a part's file - a link to the common file; in the common one - to
   the files of the parts.
2. "How to read" - the criticality levels and what the hours mean (below), once, when the file is created.
3. "Open" - the script's tables, the issues under them. Between the heading and the first issue we write nothing of
   our own - the script overwrites this place.
4. "Tests to delete".
5. "Fixed" - a fixed issue is moved here: the date and what fixed it (commit, task).

## Criticality

- `critical` - any user without special knowledge reads or changes other people's data; a main path of the user
  does not work.
- `high` - other people's data is reachable under a condition (for example, knowing the id of a record); wrong data
  is saved; a wrong result where an error costs money or has legal consequences.
- `medium` - a technical error instead of an answer, an incomplete report or search, a risk that needs access to the
  server network.
- `low` - texts, error messages, a rare case.

## Issue

```text
### <briefly: what is wrong>

- **Criticality:** high
- **Risk:** whom it affects and what happens - one or two lines.
- **What:** the essence, where in the code (`file:line`), how to reproduce.
- **How to fix:** briefly.
- **Fix with AI, h:** 2
- **Question:** whom to ask and what before the fix (the analyst, the client); none - "-".
- **Confirmed by:** a test, the code, the number of a code check finding.
- **Tests:** tests that pin how it is now.
```

- Field labels - exactly these: the script reads them. A field goes on in lines indented by two spaces.
- **Fix with AI, h** - "Time with AI" (`TERMS` in `documents.md`): AI fixes it on its own by the description, with
  tests and a full build; delivery is not counted. Unknown - "?".
- **Tests:** - the tests pass on the current behavior and flip together with the fix.

## Tests to delete

A test that was replaced by a correct one or is no longer needed; when it can be deleted - by the flow.

| Test | Why (link) | Replaced by | Deleted |
|---|---|---|---|
| `<package>.ATest.method` | `<violations report>` -> `<goal item>`: checks generated code | - | [ ] |

- **Why** - a link to the row of the violations report or of the plan where it says why.
- **Deleted** - `[x]`, when deleted.
