<!-- file version 2.2.0-dev.1 -->
# Backend tests - how it should be

Terms - `TERMS`; how to get there - `FLOW`. Differences for the project - in the main file of the part (`MAIN`).
Document keys and their paths - `documents.md`.

## 1. Coverage

The norms are for unit tests, by lines of code; generated code (Lombok methods and the code of generators like
MyBatis included) and outside libraries copied into the project are not counted. The numbers below are the defaults;
the norm of a work - in its "Goals" in `MAIN`, the column "Agreed".

- **1.1** Overall - 60% or more.
- **1.2** Business logic - 80% or more.
- **1.3** Key parts of the system, scheduled jobs included (critical and major; the list - `KEY-PARTS`, skill
  `/tests-key-parts`) - 80% or more in each class with their logic,
  always a success path and an error path.

## 2. General

- **2.1** No tests that check the same thing on the same level. The same code in a unit test and in an integration
  test is not a repeat.
- **2.2** Each level checks its own - what exactly, see the groups of this file: "5. Unit tests",
  "6. Integration tests", "7. Other tests".
- **2.3** Every test runs and checks the result, not only that it is not empty or that the answer is 200.
- **2.4** A failing test fails the build.
- **2.5** No disabled or commented-out tests.
- **2.6** No unstable tests: the result does not change from run to run.
- **2.7** Tests do not depend on the run order.
- **2.8** The result depends on the day or the time of the run -> the test sets them itself, through a replaceable
  clock.
  The code takes the current time itself and it cannot be replaced -> do not change the code: a test on the current
  time if it passes at any moment, and a note in the plan; otherwise -> ask.
  The result does not depend on the day and time -> leave the test alone.
- **2.9** Personal data in tests is made up.
- **2.10** One of the rules of this file is hard or impossible to meet -> write down why and confirm with the
  user.
- **2.11** Found a bug - whether the code may be changed, see the main file ("Agreements"); by default - **not at
  all**: the test pins how it is now, the bug goes to the issues list.

## 3. Architecture and structure

### Test code

- **3.1** Names are logical and uniform; the same things are tested the same way.
  Clear old names are not renamed separately just for one scheme;
  the class is changed anyway -> its names are brought to the common scheme.
- **3.2** Tests are in the right folders and packages.
- **3.3** No duplicated test code: proper test helpers and base classes.
- **3.4** CSV, JSON, XML and the like - in separate files, not in the test code. Up to 15 lines - may stay in the code.
- **3.5** No copies: identical files (SQL, CSV, JSON, test settings) - once; shared test data
  (for example, a company every test needs) - in the shared SQL, not in every class.
- **3.6** Each test class has its own data - as an SQL script; CSV - only where SQL cannot do it.

### Integration tests

- **3.7** They start the real application, not a test copy of its configuration.
- **3.8** A request passes the real security filters and the real `hasPermission` (or its equivalent).
- **3.9** External systems are always mocked, at the level of their client. Own services - only as an exception: the
  real bean is very hard to wire, or we check something very specific (for example, a formula variant that data
  cannot reach) + a comment in the code why it is a mock.
- **3.10** They run on Testcontainers.
- **3.11** Scheduled jobs are off in them.

## 4. Filters

What we leave alone and what we do not test.

- **4.1** The test passes, will not start failing over time, does not fail randomly and is written by all rules of
  this file -> leave it alone.
- **4.2** Generated code is tested only if it is generated from complex templates we wrote ourselves.

## 5. Unit tests

- **5.1** They check the rule and all its variants: formulas, edge cases, errors.
- **5.2** Formulas and complex helpers and utilities - in a test of their own, with all logical variants.

## 6. Integration tests

The main thing - which paths and what exactly are checked, not the coverage percentage. They cover the main business
logic.

- **6.1** Each request as a whole: a test for success, for each error, for access rights; every request parameter at
  least once.
- **6.2** Main paths - as a chain of requests from start to end, both successful and with an error. The chain is not
  a repeat of 6.1 (2.1).
- **6.3** Other people's data: in the key parts for each role - a test that someone else's record (**example:** of
  another company) is not seen in lists and cannot be opened or changed by its id.
- **6.4** Saving at the same time: in the critical parts where a new value is counted from the ones already saved
  (**example:** the next document number, a balance) - a test for two parallel saves. The test itself sets the order, so
  that the result does not change (2.6); not possible -> into the issues list.

## 7. Other tests: SQL, scheduled jobs and the like

- **7.1** An SQL test (mapper, repository) checks the query itself on a real database; it is required for queries with
  business logic: calculations, selection by rules.
- **7.2** Scheduled jobs are tested by a unit test and, if possible, by an integration test: the test starts the job
  itself.
