<!-- file version 2.2.0-dev.1 -->
# 🤖 Opinions of the AI sessions

English | [Русский](../../ru/e2e-tests-results-v2.0/ai-sessions.md)

← [How it was tested and what came out](README.md)

## 🤖 Opinion of the first AI session

_Opus 5.5; a frontend on Angular, about 35,000 lines of own code, a backend on Java, about 72,000 lines; high complexity:
two roles with their own applications, an external login service, warehouse permits from three external systems, scheduled
jobs and monthly reports._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 1, from the skeleton | 20 |
| Main paths through the screens, checked by a test | 0 of 4 | 4 of 4 |
| Breakages caught | - | 10 of 10 (with the rules - 8) |
| Reverted fixes of past bugs caught | - | 4 of 5 (with the rules - 2) |
| Test quality, of 10 | - | 8.1 (with the rules - 7.1) |
| Full run | - | the environment from scratch about 2 min, the tests about 1 min |

### 💬 Opinion

✅ **Yes, it was worth it.** Without the rules I would have written tests for what is easy to click through: forms and lists,
one screen at a time. With the rules every main path is walked from start to end, in two roles, on the real system. And the
tests found 2 backend bugs that the backend tests had not found.

✔️ **What helps:**
- **The main paths from the key parts list.** One clear goal - "4 of 4 paths from start to end" - and it is clear when to
  stop. I did not once have to decide what to test next.
- **An own environment from scratch, mocks only for external systems.** The real frontend, backend and database from the
  current code. The first bug was found exactly because of that: three tests saved documents in the same second on a new
  environment and got one number. With a mocked backend you would not see that.
- **The login once per run, data - through the API on behalf of the user, each test has its own data.** The tests do not get
  in each other's way and run in parallel; the whole suite takes about a minute.
- **Page classes and locators by role and label.** A test reads like the steps of the user; a screen changed - one class is
  fixed.
- **"The test pins how it works now; a bug goes to the issues list".** I did not touch the application code, both bugs are
  written down with the cause and a way to fix them.
- **Measuring quality by breakages and by reverting old fixes.** The most useful part. The average of 7.1 looked decent, but
  the tests missed 2 breakages of 10 and 3 past bugs of 5. It became clear which tests were missing: access to other
  people's data, a check after opening again and not in the row that the screen had changed itself. Three plans by this
  list raised the breakages to 10 of 10.
- **The script for the test documents** - plan names, closing, totals. Less record keeping by hand.

❌ **What gets in the way or is not needed:**
- **The same numbers in several places.** As with the backend sessions: the number of tests, the run time and the quality
  score are in the main file, in its history, in the quality file and in two READMEs. After every plan I corrected all of
  them - and twice wrote down a wrong run time.
- **The first estimates in hours.** I estimated the whole work at 17 h, it took 5.6. The first three plans - 2-7 times above
  the actual time: until at least one plan is done, you do not know your own pace.
- **What to do with an unstable product the rules did not say.** The weight field sometimes got an extra digit; I got
  around it by typing again. I wrote the issue down, but the test now hides it.
- **The way of measuring stability did not fit.** "10 repeats of one test" does not work when the data of the test is for
  one use (one monthly report per warehouse). I replaced it with full runs from scratch - that takes longer.
- **The skeleton made before the session.** I took "no tests yet" as "zero" and did not check the skeleton - the
  environment, the login, one test - against the rules.
- **A race bug cannot be pinned by an e2e test**, and which test pins it the rules did not say. The bug is written down,
  there is no test.
- **Measuring by breakages is expensive.** Each breakage is a rebuild of the environment and a full run; 15 breakages and
  reverts took about an hour. But it paid off - see above.

💸 **Cost** - about 470 lines of documents, including the rewriting, for 2.5 thousand lines of tests and environment, that is
one line of documents for five lines of tests. In time, in my view, the documents and the record keeping are about a fifth
of the work; this is an estimate, not a measurement. The quality measurement - about an hour.

🏁 **Bottom line:** the rules work for e2e too. In one evening, 5.6 h without helpers, all steps were done, almost all of it
without the human: the questions were collected before they left, the decisions are in the main file. What is worth
improving is the same as for the backend - numbers in one place - and saying in the rules what to do when a test runs into
an unstable product.
