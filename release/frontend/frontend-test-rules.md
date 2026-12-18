<!-- kit 2.0-dev.3 -->
# Frontend tests - how it should be

Terms - `TERMS`; how to get there - `FLOW`. Differences for the project - in the main file of the part (`MAIN`).
Document keys and their paths - `documents.md`.

A frontend test - a test of the frontend code without the real backend: logic (services, utilities, converters, field
checks, form settings, route guards) and components - what the user sees and does on the screen. A path through the
screens with the real backend - e2e tests; backend rules - backend tests. The rules are for any framework (Angular,
React, Vue and others).

## 1. Coverage

Norms - by lines of code, as the coverage tool counts them; generated code and other people's libraries copied into
the project are not counted.

- **1.1** Overall - <!-- SET: frontend.norm.unit -->60<!-- /SET -->% or more.
- **1.2** Logic - <!-- SET: frontend.norm.logic -->80<!-- /SET -->% or more.
- **1.3** Key parts of the system (critical and major; the list - `KEY-PARTS`, skill `/tests-key-parts`) -
  <!-- SET: frontend.norm.key-parts -->80<!-- /SET -->% or more in each file with their logic, always a success path
  and an error path.
- **1.4** Permissions on the screen: for each role of the main paths - a test that what the role may not use is not
  shown and cannot be clicked.
- **1.5** Where a bug the user saw was fixed before - its own test.
- **1.6** Components with logic (5.1) - <!-- SET: frontend.norm.components -->100<!-- /SET -->% with a test: their
  own or a test of the screen that covers the component to the norm of 1.3.

## 2. General

- **2.1** No tests that check the same thing on the same level. A rule in a logic test and what the user sees because
  of it in a component test - not a repeat.
- **2.2** Every test checks a result - a value, text on the screen, a request with the right data - not only that the
  component was created or the value is not empty.
- **2.3** A failed test fails the run: the test command exits with an error.
- **2.4** No disabled tests (`skip`, `xit`, `xdescribe`) and no tests that disable the others (`only`, `fit`) without
  a reason in the main file.
- **2.5** No flaky tests: the result does not change from run to run and does not depend on the order.
- **2.6** Time and timers - fake (fake timers), no real pauses; the result depends on the day - the test sets the day
  itself.
- **2.7** Found a bug - we do not fix the code: the test pins how it is now, the bug goes to the issues list.
- **2.8** Personal data in tests is made up.
- **2.9** One of the rules of this file is hard or impossible to follow -> write down why and confirm with the user.

## 3. Structure

- **3.1** A test - next to what it checks, in the same folder; the name ending - as is usual in the project
  (**example:** `note.service.spec.ts`, `NoteForm.test.tsx`).
- **3.2** Names are the same: outside - what we test (class, component, function), inside - the case and the result.
- **3.3** No duplication: fake services, model data and rendering with shared settings - in shared helpers, not copies
  in every file.
- **3.4** Response JSON and other data longer than 15 lines - in separate files, not in the test code.

## 4. Logic tests

- **4.1** A service, utility, converter, field check - a plain test, without rendering: the rule and all its variants -
  boundaries, empty values, errors.
- **4.2** Requests to the backend - through a fake backend (6.3): address, method, parameters and body of the request;
  parsing of the response and the errors. The backend response in a test - by the contract or the backend code: the
  names and types of the fields as there.
- **4.3** Settings the screen depends on (the set of form fields by document type, role permissions) - every setting:
  which fields, which are required, which are read only.
- **4.4** Route guards and request interceptors - what they let through, what not and where they send.

## 5. Component tests

- **5.1** A component with logic - a form, field checks, showing by a condition or a role - a test through rendering:
  what the user sees and does, not the inner fields and methods of the component.
- **5.2** We find an element by what the user sees: role and label (`getByRole`, `getByLabelText`, `getByText`). CSS
  classes - only if there is no other way, with a comment why. An element without a role and a label - an issue in
  `ISSUES`.
- **5.3** Requests to the backend and other things external to the component - fake; child components - real.
- **5.4** A component that only shows data, without conditions and actions - no test of its own.
- **5.5** Screen texts in files per language (**example:** `et.json`, `en.json`) -> one test for all the files: every
  text exists in all languages. Not in the test of each screen. The texts come from the backend -> no test in the
  frontend.
- **5.6** What every screen has - checked on every screen: the links at the top of the page, the "please wait" sign,
  the protection from sending twice, a request error, what stays on the screen after leaving and coming back.
- **5.7** What a test cannot show (**example:** the page layout, the focus, a double click in jsdom) -> a case for
  e2e - in the main file, "Next". A browser and Playwright on the machine - it may be checked there once; they are
  not added to the project or to the tests.

## 6. Recommended technologies

The project already has another technology - do not change it without the human's decision; the decision - in the
main file (`MAIN`).

- **6.1** Vitest - tests and coverage (v8); set up the way the framework documentation advises (**example:** in Angular
  21 and newer Vitest is already built into `ng test`).
- **6.2** Testing Library of the framework - component tests (**example:** `@testing-library/react`,
  `@testing-library/vue`, `@testing-library/angular`).
- **6.3** MSW (Mock Service Worker) - a fake backend for request and component tests. The framework has its own - it
  may be used (**example:** Angular - `HttpTestingController`).
- **6.4** Versions of new dependencies - exact, without `^`.
