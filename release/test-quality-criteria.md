# 🧪 16 test quality criteria - in plain words

Coverage shows which code the tests run. These 16 criteria show whether the tests themselves are good: whether they
are easy to live with, whether they can be trusted and whether they catch errors. The criteria are the same for all
test kinds - backend, e2e, frontend; the only difference is where to look.

Each criterion - from 1 to 10: 1-2 - bad, 5 - normal, 9-10 - a model. The sum - out of 160. How exactly we measure
and give scores - the methods of the [backend](backend-test-quality-method.md),
[e2e](e2e-test-quality-method.md) and [frontend](frontend-test-quality-method.md).

## Five groups

| Group | Criteria | Question |
|---|---|---|
| 🧱 Test code | 1 Structure, 2 Order, 4 Clarity, 5 Ease of change, 6 Ease of a new test | are the tests easy to live with |
| ⏱️ Run | 3 Run time, 9 Stability, 10 Honest result | can red and green be trusted |
| 🎯 Checking power | 7 No empty tests, 8 Real bugs, 14 Tests catch errors, 15 Would catch past bugs | do the tests really catch errors |
| 🗺️ What is checked | 11 Close to real, 12 Important checked, 13 Security | is the important checked, and the way it is in real life |
| 🤝 Handover | 16 What next is clear | can it be handed to the team |

## 🧱 Test code

### 1. Structure

Tests are in clear places, and they have shared bases - not every test on its own.
**Why:** the needed test is found in a minute, and the shared things - setup, login, data - are written once.

- **Backend:** the test of a class - in the package of that class; integration tests have shared base classes.
- **E2e:** every screen has its own page class (Page Object); login - once per run.
- **Frontend:** the test of a component - next to the component; a shared wrapper that renders the component for the
  test.

### 2. Order

The same things are named and checked the same way; no copies of files and data.
**Why:** one naming scheme - a test is found by its name; copies drift apart over time, and then it is no longer
clear which one is right.

- **Backend:** one naming scheme for tests; one data file, not five copies of it.
- **E2e:** the steps "log in", "open the list" - in page classes, not as a copy in every test.
- **Frontend:** the same service mocks - from one place.

### 4. Clarity

A test shows what it checks and why it failed.
**Why:** a failed test is fixed in minutes, not after an hour of digging.

- **Backend:** the name names the method, the case and the result.
- **E2e:** the name names the user path and the result; the steps are marked; failed - there is a screenshot, a video
  and a trace.
- **Frontend:** the name names the component, the action and what is seen on the screen.

**Example:** `cancelOrder_whenAlreadyPaid_returnsError` - backend; "the buyer finds an order by its number" - e2e.

### 5. Ease of change

A code change does not break dozens of tests for no reason.
**Why:** otherwise every change comes with "fixing the tests", and people start to disable tests.

- **Backend:** tests check the result, not every call inside.
- **E2e:** elements are found by role and label ("the Save button"), not by CSS; the layout changed - we fix one page
  class.
- **Frontend:** the same - search by role and label; snapshots of the markup (snapshot tests) that break in batches
  are a bad sign.

### 6. Ease of a new test

A new test is written in a ready structure, without long setup.
**Why:** if one test takes an hour of setup, tests are not written.

- **Backend:** ready base classes and helpers; few lines of setup in a test.
- **E2e:** login and data - by ready helpers, data is created through the API, not by clicks.
- **Frontend:** a ready wrapper with all the mocks.

## ⏱️ Run

### 3. Run time

How long all the tests take.
**Why:** long tests are run rarely, and errors are found late.

- **Backend:** the time of the tests in CI and of the full build on your own machine.
- **E2e:** the whole suite on the own environment; separately - how long the environment itself takes to start.
- **Frontend:** the whole suite - in CI and on your own machine.

### 9. Stability

The result does not depend on the run, the order of the tests and the day.
**Why:** a test that fails "sometimes" stops being listened to - and a real failure is missed.

- **Backend:** repeated runs and a random order give the same result; tests do not depend on the current time.
- **E2e:** the whole suite 10 times in a row, in parallel in several workers, without retries; no pauses like "let us
  wait 3 seconds".
- **Frontend:** the time in tests is faked; no waiting "by eye".

### 10. Honest result

A test failed - the result is red: of the build or of the run.
**Why:** if failures are hidden, green means nothing.

- **Backend:** the build is not set to "do not fail on failed tests"; no disabled tests without a reason.
- **E2e:** retries do not hide a failure; a skipped test - only with a reason.
- **Frontend:** no forgotten "run only this test" and "skip this one"; a run without tests is not green.

## 🎯 Checking power

### 7. No empty tests

No tests that pass without checking anything.
**Why:** an empty test is always green - it gives false confidence and inflates the number of tests.

**Example:**
- **Backend:** a test that checks only "response 200" or "not null".
- **E2e:** a test that only clicks and moves between screens, but does not check what came out.
- **Frontend:** a "should create" test with one check "the component was created" - Angular creates such a test by
  default.

### 8. Real bugs

The tests found real errors in the code, and do not only glow green.
**Why:** this is direct proof that the tests work. Every bug found is written into the issues list, not fixed
silently.

- **All kinds:** a bug in the issues list has a "Tests:" line - the test that shows it.

### 14. Tests catch errors

A test notices when a small error is put into the code.
**Why:** coverage says "the code was run", and this criterion - "the test would notice a breakage".
**How:** one at a time we put plausible errors into the code - `>` instead of `>=`, a dropped access check - and see
whether a test fails. This is mutation testing.

- **Backend:** 12 errors in 6 key classes.
- **E2e:** 6-12 breakages on the main paths - in the frontend, in the backend and where they meet; for each one the
  environment is rebuilt.
- **Frontend:** mutation testing with Stryker.

### 15. Would catch past bugs

Real past bugs would not get through.
**Why:** a check on real errors, not on made-up ones.
**How:** we take 5 fixed bugs from the history, temporarily bring the code back to how it was before the fix - the
bug is in the code again - and see whether a test fails.

- **Backend:** bugs from the git history.
- **E2e:** bugs that the user saw.
- **Frontend:** interface bugs.

## 🗺️ What is checked

### 11. Close to real

A test works with the real application, database and access rights; mocks - only for external systems.
**Why:** a test on mocks of its own classes checks the mocks, not the program.

- **Backend:** integration tests bring up the real application and a real database in a container.
- **E2e:** the environment from scratch with one command - real frontend, backend, database and login; project data.
- **Frontend:** the component is rendered for real, with all nested ones; a mock - only for requests to the server.

### 12. Important checked

The main user paths are checked from start to end.
**Why:** it is more important to check "submit an application as a whole" than a hundred small things one by one.

- **Backend:** the main paths from the key parts list - as a chain of calls.
- **E2e:** the main paths are walked through the screens; what the backend tests already check is not repeated.
- **Frontend:** key screens and forms from the key parts list.

### 13. Security

Access rights and login are checked.
**Why:** an error in access rights means other people's data in the hands of strangers.

- **Backend:** access rights tests; every vulnerability that the security check found has its own test.
- **E2e:** under different roles: someone else's data is not visible, what is not allowed does not open.
- **Frontend:** pages are closed by roles; what should be hidden is hidden.

## 🤝 Handover

### 16. What next is clear

The work can be handed to the team: what is covered, what is not, which bugs were found.
**Why:** tests are also knowledge about the system; what is not written down leaves together with the person.

- **All kinds:** the main test file, the issues list with a "Tests:" line, the list of key parts and main paths.
