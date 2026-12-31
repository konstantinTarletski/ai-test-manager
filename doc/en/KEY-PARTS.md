<!-- file version 2.2.0-dev.1 -->
# 🗝️ Key parts of the system: how AI finds them

English | [Русский](../ru/KEY-PARTS.md)

Without key parts it is unclear what to test first and how much of the important code is covered by tests. So before the
first work AI makes a list of them - across the whole system: backend and frontend in one table.

This is a separate skill - `/tests-key-parts`: the flow calls it itself, but it can also be run on its own, without a
work.

**Example:**
```text
cd ~/code/my-project
claude
/tests-key-parts docs/key-parts.md
```

## What a key part is

A part without which the main paths of the system cannot be walked and people cannot work normally (login is broken, the
main objects are not saved). Or one where an error:
- costs money or has legal consequences - calculations, amounts, reports to the state;
- corrupts data that is hard to fix later;
- goes outside - exchange with other systems;
- lets in someone without rights;
- happens without a person, and nobody notices it at once - scheduled jobs.

**Importance:**
- **critical** - without it a main path cannot be walked; money, legal consequences, data corruption, rights;
- **major** - work is possible, but much harder or only with a workaround;
- **minor** - inconvenient, but does not stop the work.

The key ones are critical and major.

**Main path** - what the system is used for every day. The list comes from the spec or from the analyst.

## What the list looks like

**Example** (a made-up order system):
```text
| # | Part           | What it does         | Importance | Screen (frontend)      | Entry (backend)                            | Where the logic is     | SQL                |
|---|----------------|----------------------|------------|------------------------|--------------------------------------------|------------------------|--------------------|
| 1 | Login          | login and rights     | critical   | /login, LoginPage      | POST /auth/login, AuthController.login     | AuthService.login      | -                  |
| 2 | Order          | create, save         | critical   | /orders/new, OrderForm | POST /orders, OrderController.create       | OrderService.create    | -                  |
| 3 | Amount         | price, discount, tax | critical   | -                      | -                                          | PriceService.calculate | -                  |
| 4 | Monthly report | export to CSV        | major      | /reports, ReportPage   | GET /reports/month, ReportController.month | ReportService.month    | ReportMapper.month |

Main paths:
1. Place an order: login → 1 → 2 → 3
2. Get a report: login → 1 → 4
```

- Critical first, then major, then minor.
- Each part says where it is: the screen on the frontend, the entry on the backend (a request, a scheduled job, an
  exchange), the class and method with the logic; SQL - if the query has business logic.
- The header has the date and the commits of each repository the list was made from.
- The team confirms the list - the analyst or the tech lead; the header says who and when.

## When it is made and updated

- **Made** - before the first work, if the project has no list yet; or when asked (the example - at the start).
- **Updated** - before every work AI checks whether it is out of date:
  - files from the table have changed since the commits in the header → it updates only those rows;
  - a new entry point appeared (a request, a scheduled job, an exchange) → it checks whether this is a new key part;
  - none of this → the list is up to date, no matter how many commits have passed.

It is in `docs/key-parts.md` - one for the whole system, common for all test kinds
([structure in the project](PROJECT-STRUCTURE.md)).

## What the work needs it for

- **What comes first** - inside each step the tests are written by key parts, critical first: if time runs out, the
  important part is done.
- **Coverage of the important** - a separate goal of the work (**example:** backend - 80% in each class of the key
  parts).
- **Main paths** - integration tests check them as a chain of calls, and e2e - through the screens.
- **Quality** - the errors for the check "do the tests catch errors" are put into the critical parts
  ([QUALITY.md](QUALITY.md)).
