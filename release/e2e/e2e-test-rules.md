<!-- file version 2.2.0-dev.1 -->
# E2e tests - how it should be

Terms - `TERMS`; how to get there - `FLOW`. Differences for the project - in the main file of the part (`MAIN`).
Document keys and their paths - `documents.md`.

An e2e test - a robot in a real browser walks a user path through the real application: frontend, backend, database.
Every branch and every error is checked by unit and integration tests; e2e - the main paths through the screens.

## 1. Coverage

- **1.1** Every main user path that goes through screens (`KEY-PARTS`) - at least one test;
  critical first.
- **1.2** A path without a screen (exchange with another system, scheduled job) - not e2e: it is checked by chains of
  backend tests.
- **1.3** Inside a path - a successful pass and the main errors that the user sees; the other branches - in backend
  tests.
- **1.4** Permissions: for each role of the main paths - a test that other users' data is not visible in lists and
  does not open by a direct address.
- **1.5** A variant of a main path where a bug the user saw was fixed before - its own test.

## 2. General

- **2.1** One test - one user scenario; steps - `test.step` with the name of the path step.
- **2.2** A test does not depend on other tests or on the run order.
- **2.3** No fixed pauses (`waitForTimeout`, `sleep`): we wait for what must appear on the screen.
- **2.4** A test does not fail randomly; failed randomly - fix it at once, do not add retries instead of a fix. The
  cause is in the product -> to the issues list; a workaround in the test - only by the human's decision.
- **2.5** No disabled tests (`test.skip`, `test.fixme`) without a reason in the main file.
- **2.6** Failed - a screenshot, a video and a trace are kept.
- **2.7** Found a bug - whether the code may be changed, see the main file ("Agreements"); by default - **not at
  all**: the test pins how it is now, the bug goes to the issues list. A bug that an e2e test cannot pin reliably
  (**example:** a race of two saves) - to the issues list, in the "Tests:" line - which test would pin it.
- **2.8** One test suite, two environments: own environment (4a) - the whole suite, creating, changing and deleting
  are allowed; shared environment (4b) - only smoke tests, read only.
- **2.9** Addresses of the environments, logins and passwords - in environment variables, not in the code.

## 3. Elements and checks

- **3.1** We find an element by what the user sees: role and label (`getByRole`, `getByLabel`, `getByText`).
  CSS classes and XPath - only if there is no other way, with a comment why. An element without a role and a label -
  an issue in `ISSUES[frontend]`.
- **3.2** We check the result that the user sees: table rows, values, a message, a new status - not
  only "the page opened". What the server saves we check after a new search or opening, not in the row the screen
  changed by itself.
- **3.3** Checks - ones that wait by themselves (`expect(...).toBeVisible()`, `toHaveText`), not a one-time read of a
  value.

## 4. Environment

- **4.1** Frontend and backend - real.
- **4.2** Login - real, through the test login system.
- **4.3** Smoke tests - not a separate suite, but tests of the suite with the tag `@smoke`; they pass on both
  environments and are written by the rules of the shared environment: read only (4b.3), data - from the screen (5.6).
  A test that creates or changes data does not get the `@smoke` tag. On the shared environment only tests with the
  `@smoke` tag are run.

## 4a. Own environment

Started from scratch for every run; the whole suite runs on it, creating, changing and deleting are allowed.

- **4a.1** Everything that can be, we start for real in containers (7.1): the database, the backend and the frontend
  from the current code, everything the application does not start without (for example, the service registry), the
  proxy, the tests themselves. What repeats production (database, application server, Java, service registry,
  migrations) - the same versions as in production. The environment lives next to the tests (`STAND`): start it - one
  command, run the tests - a second one (7.2).
- **4a.2** External systems, except login (4.2) and ready-made data (5.2) - mocks in containers (7.3): they answer the
  way the test needs. Real test ones - only if the path cannot be walked without them.
- **4a.3** The proxy inside the environment serves the address that the application is registered with in the login
  system (7.5).
- **4a.4** The database - from scratch for every run: migrations and the project test data (5.3).

## 4b. Shared environment

The project's test environment where people and other systems work.

- **4b.1** Whether the shared environment is needed is decided by the human; the decision - in the main file (`MAIN`).
  There are already tests on the shared environment - ask what to do with them.
- **4b.2** Only smoke tests: 3-5 tests of main paths, critical first. They check what the own environment does not
  have: installation settings, a database with past data, neighboring systems.
- **4b.3** Read only; writing - only on the human's request.

## 5. Data

- **5.1** Personal data - made up.
- **5.2** Ready-made data - what the test does not create itself (reference lists, a list of cities from an external
  system, postal code lookup by address) - is not mocked.
- **5.3** Project test data (`SEED`) - as it is; in the test - a comment where the data comes from. A dump of a real
  database and the data of backend tests are not used.
- **5.4** The needed data is missing - add it to the project test data through the backend, not with your own script
  next to the tests; does not work out - ask the human.
- **5.5** A test that changes data first creates its own record (faster through the API) with a unique name and
  changes only that record; it does not touch records from the project test data.
- **5.6** On the shared environment we do not check exact numbers and do not write specific records into the test -
  we take them from the screen (the first row of a list, a record found by search).

## 6. Structure

- **6.1** Login - once per run, tests reuse the session.
- **6.2** Common steps - in fixtures and helpers; a screen that several tests use - a page class
  (Page Object): its elements and actions in one place.
- **6.3** The file and test name - by the user path and the result.

## 7. Recommended technologies

The project already has another technology - do not change it without the human's decision; the decision - in the
main file (`MAIN`).

- **7.1** Docker - the environment and the tests in containers.
- **7.2** Docker Compose - the whole environment with one command.
- **7.3** WireMock - mocks of external systems.
- **7.4** Playwright Test in TypeScript - the tests; the exact version, without `^`, the same as that of the Playwright
  Docker image.
- **7.5** Caddy - the proxy.
