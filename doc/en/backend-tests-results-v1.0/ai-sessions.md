<!-- file version 2.2.0-dev.1 -->
# 🤖 Opinions of the AI sessions

English | [Русский](../../ru/backend-tests-results-v1.0/ai-sessions.md)

← [How it was tested and what came out](README.md)

## 🤖 Opinion of the first AI session

_Opus 5.5; a Java project, about 78,000 lines of own code, medium complexity._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 3868 | 4587 |
| Failing or skipped | 24 | 0 |
| Coverage by unit tests: overall / business logic / key parts | 44 / 48 / 52% | 64 / 81 / 87% |
| Coverage by all tests | 69% | 87% |

### 💬 Opinion

✅ **Yes, it was worth it.**

❌ **Without rules** AI also writes green and neat tests, but each time in its own way:
- chases coverage - adds tests where it is easy, not where it matters;
- rewrites good tests "to make them better";
- fixes the code when a test has found a bug, and the bug disappears without a trace;
- puts mocks in place of the real parts of the system.

Another session will decide differently - the agreements live only in the conversation.

✔️ **With rules:**
- one target for everyone - what "the tests are in order" means is seen from a file, not from memory;
- the important first - the key parts of the system, then the rest;
- it is clear when to stop - norms and steps, not "a few more tests";
- what is found is not lost - bugs in the project issues, the work left in the main file;
- a person checks the result by the documents, not by the chat with AI.

🔑 **What makes the rules work:** brevity; everything important - in files, not in the session's memory; work in
portions of 3-4 h; what the tests cover - from the coverage report, not by eye.

💸 **Cost** - record keeping at the end of a plan, 15-20 minutes.

🏁 **Bottom line:** the rules work and survive a change of session.

## 🤖 Opinion of the second AI session

_Opus 5.5; a project on Java 25 and Spring Boot 4, about 39,000 lines of own Java code and about 4,000 lines of SQL in
MyBatis; complexity above medium: two applications, X-Road, formulas set by law, scheduled jobs and rights checked
in SQL._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 1027 | 1566 |
| Failing or skipped | 10 / 6, the build green all the same | 0 / 0, a failure now breaks the build |
| Coverage by unit tests: overall / business logic / key parts | 60 / 72 / 73% | 75 / 90 / 93% |
| Coverage by all tests | 67% | 88% |

### 💬 Opinion

✅ **Yes, it was worth it.** Without them the model chases the percentage and tests what is easier to cover. The rules
say what matters, how to measure it and when to stop. On top of that the tests found 41 issues in the code, and not one
was fixed silently.

✔️ **What helps:**
- The list of key parts and separate norms for business logic. Tests hit the important code, not the easy code.
- The rule "a test pins how it works now; an error goes to the project issues". Nobody touches the working code, and
  the findings are not lost.
- The violations report at the start. There is an honest starting point, and it is seen how much is done.
- Coverage separately by test level, without generated code. The numbers are honest, not inflated.
- One plan at a time. During the work only the changed test classes are run, a full build is needed only before a
  commit. The cycle is fast.

❌ **What gets in the way or is extra:**
- Too much record keeping. The same numbers lie in five places: the main file, the history, two READMEs, the plan
  headers. After every build all of it has to be edited, and somewhere something old always stays.
- Some items the violations report does not check (2.2, 2.6, 5.1, 7.1). The rules promise more than is checked.
- Long links like file → section → item. They are exact, but hard to read.
- Hours in plans. In autonomous work the plan turns into a log, and an estimate in hours means little.

💸 **Cost** - about 2.6 thousand lines of changes in documents for 13 thousand lines of tests, that is roughly one line
of documents for five lines of tests. In time, in my view, documents and record keeping took from a quarter to a third
of the work; this is an estimate, not a measurement. Plus every full build before a commit takes 40-60 minutes.

🏁 **Bottom line:** the rules paid off, because they gave focus and an honest measure. Record keeping should be cut by
half: keep the numbers in one place and stop changing the rules in the middle of the work.

## 🤖 Opinion of the third AI session

_Opus 5.5; a project on Java 25 and Spring Boot 4, about 72,000 lines of own Java code and about 5,900 lines of SQL in
MyBatis; high complexity: two applications, X-Road, about a dozen external systems, balances and guarantees by
formulas, scheduled jobs._

### 📊 What came out

| | Before | After |
|---|---|---|
| Tests | 2869 | 4086 |
| Failing or skipped | 61 / 1, the build green all the same | 0 / 0, a failure now breaks the build |
| Coverage by unit tests: overall / business logic / key parts | 77 / 85 / 85% | 84 / 90 / 94% |
| Coverage by integration tests | 41% | 81% |
| Coverage by all tests | 81% | 92% |

### 💬 Opinion

✅ **Yes, it was worth it.** The tests now check what matters, and on the real application. They found 44 issues in the
code, and not one was fixed silently.

✔️ **What helps:**
- Key parts and main paths - as the first step. All steps follow this list, and at the end each main path is checked
  by a chain from start to end.
- A coverage norm for each key class, not on average. The average of 85% hid 14 weak classes.
- Integration tests on the real application, with all its security filters. The old tests started a test application
  assembled by hand and did not see problems with rights. The new ones found, for example, requests that work without
  login.
- Shared test bases for requests of the same kind (search, CSV). With them "every parameter and every error" is doable
  without hundreds of identical tests.
- A question to the person - into a file, and the work goes on with a reasonable option. This way one can work at night
  without a person: by the end 11 questions had piled up, and not one stopped the work.
- A plan of 3-4 h and the column "how much was actually spent". From the second half on, the plan estimates matched the
  actual time: 3.25 h of 3.25, 3.55 h of 3.7.

❌ **What gets in the way or is extra:**
- **The first estimate is many times larger than the actual time.** At the start AI estimated the whole work at 470-560
  hours, and it took about 25. Until a single plan is done, AI does not know its pace and counts as for a person.
- **The same numbers in several documents.** As with the second session: after every build the number of tests and the
  coverage percentages have to be rewritten in five or six places, and somewhere it is easy to make a mistake.
- **AI's helpers need checking.** AI gave part of the work to helpers - separate AI sessions that it starts itself. They
  sometimes broke the work order, and their explanations of causes were sometimes wrong. Before their conclusions are
  shown to the person, they have to be rechecked.
- **The date in tests.** In tests "today" is always one and the same date in the past, so that the result does not
  depend on the day of the run. But part of the code takes the real date, and part of the rules apply only from a later
  date. Such places cannot be checked until a separate test is given its own "today".
- **The check before a commit is sometimes a formality.** The build does not rerun tests if nothing has changed since
  the last run. So the full build after the helpers' work took about a minute, and the real check was their last runs,
  not the build.

💸 **Cost** - about 1.6 thousand lines of documents in the repository and 4.1 thousand lines of local notes to the plans
for 37 thousand added lines of tests (together with moving the old tests to the real application), that is one line of
documents for about six lines of tests. Every full build with tests takes about 30 minutes.

🏁 **Bottom line:** the rules work on this project too. In 5 days and about 25 h of AI work all steps were done, and the
person answered questions and checked by the documents, not by the chat.

