---
name: tests-key-parts
description: Key parts of the system - find the parts, their importance and the main user paths, across the whole system (backend and frontend in one table); tests of any kind need them - what to test first and how to count the coverage of what is important. What to write where - by a parameter: the result file (key KEY-PARTS in documents.md), the flow of the test kind gives it. Use when there is no result yet, it is out of date, or when asked for "key parts", "main paths". Invoked as /tests-key-parts <result file>.
---
<!-- file version 2.2.0-dev.1 -->

# /tests-key-parts - key parts of the system

Parameter - the path of the result file (key `KEY-PARTS` in `documents.md`); none - ask. Terms - key part,
importance, main path - `terms.md`: two levels above the real skill folder (`readlink -f`), next to the `skills/`
folder. When to make and update it - by the flow of the test kind ("0. Documents -> 0.5"); here -
what to write inside.

## How to make the list

We find the parts of the system, their importance and the main paths - across the whole system: backend and
frontend in one table.

```text
<!-- file version <number - from the same line at the start of this skill> -->
# Key parts of the system

Date: <YYYY-MM-DD>
Commits: <repository> <commit>, <repository> <commit>
Confirmed by: <who, when> | not yet

## Parts

| # | Part | What it does | Importance | Screen (frontend) | Entry (backend) | Where the logic is | SQL |
|---|---|---|---|---|---|---|---|
| 1 | <part> | <one line> | critical | <app>: <screen address><br>`<Screen>` | `POST /<path>`<br>`<Controller>.<method>` | `<Service>.<method>` | `<Mapper>.<method>` |

## Main paths

1. <path>: <step> -> <part number> -> <part number>
```

- **Commits** - of each repository whose files are linked (backend, frontend).
- Rows - critical first, then major, then minor; the key ones are critical and major.
- **#** - the part number; the main paths refer to it.
- **Importance** - critical, major, minor (terms).
- **Screen (frontend)** - the app (if there are several), the screen address and the screen file; no screen (machine
  API, scheduled job) - "-".
- **Entry (backend)** - a REST request, a scheduled job or an exchange operation with another system, and the
  `Class.method` that receives it.
- **Where the logic is** - the `Class.method` with the business logic.
- **SQL** - the `Mapper.method`, if the query has business logic; none - "-".
- A link goes to the file, the method is text; no line numbers: they go stale after the first edit.

The team (analyst, tech lead) confirms the list; the header says who and when.
