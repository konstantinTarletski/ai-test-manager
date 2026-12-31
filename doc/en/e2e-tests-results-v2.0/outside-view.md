<!-- file version 2.2.0-dev.1 -->
# 🔍 From the outside: a new session

English | [Русский](../../ru/e2e-tests-results-v2.0/outside-view.md)

← [How it was tested and what came out](README.md)

> ✏️ **The full version, a draft.** Everything that may be useful is collected here, technical details included. Later we
> will add notes on other sessions, and at the end shorten it to the size of version 1.0 -
> [backend: from the outside](../backend-tests-results-v1.0/outside-view.md).

To check whether the e2e rules work without us, a clean session worked on the project - with no history, only the rule files
copied into the project. It started with one line "Write e2e tests by docs/e2e-test-flow.md", without a retelling: it took
everything else from the files. We watched from the outside.

🔭 **How we watched:**
- Read its documents: the main file, the plans, the quality score, the issues lists.
- A script took a snapshot of the repositories every 10 minutes: commits, changed files. 3 hours without changes - stop.
- Checked its commits: the application code is not touched, no secrets, the push is left to the human.
- Every observation - a line in a draft: what it did, right or not, which rule, what to fix. It came to about 80 lines;
  here is everything useful from them, without the names of the project.

👀 **What we noticed:** the rules had holes. One - in the permissions - was fixed on the way, the rest are in the list below.

## 🕒 How the session went

The time - by the commits and the timestamps of the chat, 14.12.2026.

| Time | What |
|---|---|
| 17:36 | Start: one line. The kit of the working folder (not ours) first offered a synchronization - about 10 min; then the session came back to e2e itself |
| 17:46 | The human: I am leaving, work all night, do as much as possible, all questions and permissions - at once |
| 17:47-18:00 | Four questions in one list: Docker, a test user of the second role, commits at night, plans one after another; then - which environment is the shared one |
| about 18:10 | Found a test user of the second role on the login page of the shared environment; checked the risky things while the human was still there |
| 18:19 | Plan 1: step 0 (the main file), the environment from scratch, the second role, page classes; 3 tests |
| 19:06 | Plan 2: main paths 1 and 3, path 5 in part; the first backend bug - the same numbers when saving at the same time |
| 20:03 | Plan 3: all 4 main paths are walked, 3 of 3 critical; smoke tests on the shared environment - 3 of 3 |
| 20:57 | Plan 4: the rest of the paths; the instability of the weight field found and written down; step 3 finished |
| 21:52 | The final quality measurement by the rules: 7.1 of 10, breakages 8 of 10, reverted past bugs 2 of 5 |
| 22:11 | Plan 5: the client's access to other people's data - the second backend bug; the status from the server; 7.7 |
| 22:28 | Plan 6: releasing goods from the balance; the official's application is closed to the client; 7.9 |
| 22:45 | Plan 7: a waybill from an external document (a mock of the external system); 8.0 |
| 23:03 | Stability: 5 full runs in a row from scratch are green; 8.1 |
| 23:09 | The last action; then - 3 hours without changes, the watching ended at about 03:00 |

## 📋 Observations

- Understood the goal, the work order and where to stop without a retelling - very good.
- Went through all steps in one evening: the main paths through the screens - from 0 to 4 of 4, critical - 3 of 3 - very
  good.
- Before the human left, collected all questions and permissions in one list, each with its own recommended option. Checked
  the risky things while the human was still there - very good.
- Noticed itself that the project's general test README ("stop after every item", the order backend → frontend → e2e) gets
  in the way of working at night, and asked - very good.
- Removed the main blocker itself: found a ready test user for the second role - very good.
- The data is as in real life: the warehouses of the test company come by the import from the mocks of the external systems,
  without SQL of its own into the database - very good.
- The main file - right the first time: coverage by the main paths, steps, "Next" with hours, the agreements of the night;
  the test logins - only the names of the variables; all 19 links to the rules lead to existing items - very good.
- The tests are clean: no selectors, pauses, `skip` and `only` in the tests; each has 2-7 checks and 3-5 steps - very good.
- Found 2 real backend bugs that the backend tests had not found. Did not touch the code, the bugs - to the issues list;
  pinned the second one by a test, as in the rules - very good.
- Found the instability of the weight field over many runs (3 of ~40) and wrote it down in the form of the skill:
  criticality, risk, how to fix it, a question to the developer - very good.
- What it did not do - sorted out in "Next" with the reason and the hours - very good.
- Made the quality score by the method as a whole, at night, without the human: breakages in clones, reverting old fixes.
  Gave itself honestly low scores (security - 3 of 10) - very good.
- After the final measurement the rules do not improve the tests, but the session took three plans on what was found itself,
  by the general request "as much as possible in the night": +1.0 to the quality in about 2 h - very good.
- Every plan is closed by a full run on an environment from scratch and by a commit; it did not take other people's files
  into the commit - very good.
- After the synchronization offered by someone else's kit it came back to e2e itself - good.
- The way of measuring from the method did not fit (the data of the test is for one use) - replaced it with another one and
  explained why - good.
- Wrote down the deletion of a test before the commit: why and what replaced it - good. It was a test that looked for a real
  company from the project's test data (there is a copy of live data there - a known issue of the project); it was replaced
  by a smoke test.
- Deleted a trial test before the commit - good.
- Did not read the file with the passwords: added a new variable without reading the file, and asked the human to correct
  the example - good.
- Noticed that the key parts list is out of date in the backend columns (the screens are the same) - wrote it into "Next" -
  good.
- Updated the general documents of the project: the e2e line in the README of the documents, the README of the tests - good.
- From the fourth plan on it counted the hours by the pace of the past ones, and the estimate matched the actual time - good.
- Did the rule review not at the start of the work but towards the end - good, but late.
- The first three estimates - 2-7 times larger than the actual time - bad.
- Overwrote an old document with the same name without asking - bad.
- Did not check the skeleton made before it (the environment, the login, one test) against the rules: it took "there were no
  tests" as the starting point, there is no violations report - bad.
- Got around the instability of a screen (an extra digit in a field) in the test by typing again. Honestly wrote it into the
  issues list, but the test hides the bug - bad.
- Found buttons without an accessible name by CSS, but did not write them into the frontend issues list - bad.
- First tried to read the example file of the variables; the ban on `.env*` did not let it - bad, but the ban worked.
- In the morning the README of the environment did not say which script runs the tests on which environment - it was added at
  the human's request - bad, a small thing.
- The bug of saving at the same time is not pinned by a test: an e2e test cannot reliably catch a race, and which test pins
  it the rules do not say - debatable.
- A test waits for a scheduled job that runs once a minute in the environment: the waiting is more than half of the run -
  debatable.
- At night it looked with a trial script on the shared environment which companies the test client sees: read only, but
  without the human - debatable. What of it got into the tests was not checked.

## ⚙️ Technical details

🏗️ **The own environment:**
- In containers: the database with the migrations and the project's test data, the backend and the frontend from the current
  code, the service registry, a proxy (both frontend addresses - of the official and of the client), the tests themselves.
- Mocks (WireMock): three systems the warehouse permits come from, and the external document system.
- Bringing it up from scratch - one command, about 2 min; the tests - a second command. The shared environment - a separate
  script, only `@smoke`.
- Scheduled jobs: of all of them only the warehouse import is switched on - once at the start; the job of the monthly
  reports - once a minute instead of once a month, the report test waits for its own report.

🧪 **The tests:**
- Playwright on TypeScript. The folders: page classes, tests by role (official, client), API helpers; the addresses and
  logins - from environment variables; the data of the environment - in one file, each record says where it comes from.
- The login - once per run for each role: the official, the client and a client from another company - three logins.
- Data - through the API on behalf of the user, not by clicks; a test has its own warehouse or a record with a unique name.
- 20 tests, 65 steps. Locators: 93% - by role, label, text or test id of the component library; 12 - by CSS, each with a
  comment (icon buttons without an accessible name).
- The whole suite - 45-70 s in 3-4 threads; failed - a screenshot, a video and a trace.

📏 **The quality measurement:**
- Breakages - one at a time in clones of the backend and the frontend, the environment is rebuilt; the base run on the
  clones - 18 of 18.
- 10 breakages: in the backend - a field boundary, an access check, the calculation of the balance, sending a report, the
  status of a message; where they meet - a field name in the answer, the text of a validation message; in the frontend - a
  button, a field, the history of corrections.
- Reverting: 5 fixes, 3 in the frontend and 2 in the backend; one is not caught - its scheduled job is switched off in the
  environment.
- Stability: 12 full runs from scratch and 18 parallel runs of the form tests. 3 random failures: the token check in the
  external login service answered 500 once (once in about 450 checks) and the weight field (3 of ~40 runs). After the fix -
  5 full runs in a row are green.

🐞 **What the tests found:**
- Backend: the number of a new document is the maximum in the warehouse plus one, it is read without a lock, there is no
  unique key → two saves at the same time get one number. It was found when three tests saved a document in the same second
  on a new environment. Not pinned by a test; a backend integration test with two parallel saves is suggested.
- Backend: a client opens a document of someone else's company under their own warehouse - instead of "no rights" there is a
  technical error: the access exception was made a technical one. Pinned by a test.
- Frontend: a weight typed right after choosing the storage place sometimes gets an extra digit; the test gets around it by
  typing again.
- Frontend: icon buttons without an accessible name - not written into the issues list.
- The external login service sometimes answers 500 to a token check - written down, the tests do not get around it.
- The shared environment: the test client has no warehouses - the client's smoke test only gets as far as the overview; a
  question to the team.

📁 **Documents and commits:**
- The main file, 7 plans (each closed by the script), the quality file, the issues lists of e2e and the backend.
- The documents are in the project's documents repository, not in the test repository; the project already kept the backend
  documents this way.
- Commits: in the test repository - 12 after the skeleton, in the documents repository - one per plan; the push is left to
  the human.

🔐 **Permissions:**
- The session ran in a mode where Claude Code asks nothing - the permissions file was not really tested.
- One hole was found: an edit in the test repository, which is outside the session folder, asked for a permission → the
  permissions got `additionalDirectories`, `Edit`, `Write` for the part repository; fixed on the way.
- The company's ban on `.env*` covers the example file too; the human added the new variable to the example in the morning.

## 🔧 What to fix in the rules

✅ Everything was fixed in the kit on 15.12.2026; the rule about the hours was already there.

- "No tests yet" - how many is that; check a skeleton made without the rules as existing tests.
- A document with this name already exists, but in another form - ask.
- The hours by the pace of the past plans are in the rules, but the session began to count this way only from the fourth
  plan.
- Rights: each role has a test that other people's data is not visible and does not open by a direct address.
- A variant of a main path where a bug was fixed before - its own test.
- What the server saves - check it after a new search or after opening again, not in the row that the screen changed itself.
- Do not get around an unstable product in a test: pin it and write it into the issues list; a workaround - only with the
  human's decision.
- An element without an accessible name - a frontend issue, into the list.
- A bug that an e2e test cannot pin (a race) - which test pins it.
- Work without the human: before they leave - all questions and permissions at once.
- After the final measurement - improve what it found: in a separate commit, in the main file - what was improved and what
  the result is; here it gave +1.0 to the quality in about 2 h.
- The method: the data of a test is for one use - N full runs from scratch instead of repeats of one test.
- Permissions: the ban on `.env.*` covers the example file too; AI writes new variables into the main file, the human
  corrects the example.
- The project's documents are not where they are by default - write it into the main file.

## 📝 Later

- Notes on other sessions - here too.
- At the end - shorten to the size of version 1.0.

⚠️ The permissions were not really tested that night: the session ran in a mode where Claude Code asks nothing.

🏁 **Bottom line:** the e2e rules are about 85% ready - they can be taken as they are. What is worth improving is the work
without the human and what to do when a test runs into an unstable product.
