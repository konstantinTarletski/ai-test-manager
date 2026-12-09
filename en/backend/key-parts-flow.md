# Key parts of the system - how to find them

Terms - `terms.md`.

## When we run the flow

- Its result does not exist in the project yet.
- The result is out of date - since the commits in its header (`git diff --name-status <commit>` in each repository):
  - files from its table changed -> update only those rows;
  - a new entry point appeared (REST controller, scheduled job, exchange with another system) -> check whether it is a new key part.

  None of this -> the result is current, however many commits have passed.
- Someone asked.

## How to make the list

We find the parts of the system, their importance and the main paths. The flow is about the whole system: backend and frontend in one table.

The result is a file:

```text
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
- Rows - critical first, then major, then minor; key parts are critical and major.
- **#** - the part number; the main paths refer to it.
- **Importance** - critical, major, minor (`terms.md`).
- **Screen (frontend)** - the app (if there are several), the screen address and the screen file; no screen (machine API, scheduled job) - "-".
- **Entry (backend)** - REST request, scheduled job or exchange operation with another system, and the `Class.method` that receives it.
- **Where the logic is** - the `Class.method` with the business logic.
- **SQL** - the `Mapper.method` if the query has business logic; otherwise "-".
- A link goes to the file, the method is text; no line numbers: they go stale after the first edit.

The team (analyst, tech lead) confirms the list; the header says who and when.
