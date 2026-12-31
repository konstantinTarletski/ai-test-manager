<!-- file version 2.2.0-dev.1 -->
# 📊 E2e tests: how it was tested and what came out

English | [Русский](../../ru/e2e-tests-results-v2.0/README.md)

> 🏁 **In short: it was worth it.** On a project without e2e tests AI, working by the rules, went through all steps in one
> evening: 4 of 4 main paths through the screens are checked from start to end, the test quality is 7.1 of 10, a real
> backend bug was found. Improvements after the measurement, at the human's request, raised the quality to 8.1 and found
> a second bug.

The rules - [release/e2e/e2e-test-flow.md](../../../release/e2e/e2e-test-flow.md) and
[release/e2e/e2e-test-rules.md](../../../release/e2e/e2e-test-rules.md). Backend -
[backend-tests-results-v1.0](../backend-tests-results-v1.0/README.md).

## 🔬 How it was tested

- 🧪 **A real project** - the third one from the [backend report](../backend-tests-results-v1.0/README.md): a frontend on
  Angular, about 35,000 lines of its own code; a backend on Java, about 72,000 lines. There were no e2e tests: only a
  skeleton - an own environment, the login and one test, made before the session.
- 🤖 **A separate AI session.** It started with one line "Write e2e tests by docs/e2e-test-flow.md" and took the rest from
  the rule files copied into the project. At the end it said what came out and whether it was worth it →
  [ai-sessions.md](ai-sessions.md)
- 🔍 **We watched from the outside:** would it manage without us → [outside-view.md](outside-view.md)
- 📏 **16 quality criteria**, plus breakages and reverted fixes of past bugs: do the tests really catch errors →
  [test-quality.md](test-quality.md)
- ⏱️ **Time** - by the timestamps of the conversations → [time.md](time.md)

## 🏁 What came out

| | At the start | Now |
|---|---|---|
| Main paths through the screens, checked by a test | 0 of 4 | **4 of 4** |
| Critical paths | 0 of 3 | **3 of 3** |
| Tests | 1, from the skeleton | **20** |
| Smoke tests on the shared environment | - | 3 of 3 |
| Test quality, of 10: with the rules → after the improvements | - | 7.1 → **8.1** |
| Full run | - | the environment from scratch about 2 min, the tests about 1 min |

🔍 [The outside view](outside-view.md): the e2e rules are about **85%** ready - they can be taken as they are.

**What got better:**
- 🧭 All main paths through the screens are checked from start to end, with the main errors the user sees.
- 🐞 2 real backend bugs found that the backend tests had not found, and 2 issues of the environment and a screen - all in
  the project's issues lists, the code not touched.
- 🎯 The tests catch errors: 10 breakages of 10 and 4 reverted fixes of past bugs of 5; with the rules it was 8 and 2.
- 🏗️ An own environment from scratch with one command: the real frontend, backend and database from the current code, mocks
  only for external systems.
- 🌙 Almost all the work - in the evening and at night without the human: the questions were collected before they left, the
  decisions and what is left - in the main file.

**What is not right yet:**
- 🔐 The rights of the official by the kind of warehouse are not checked: the environment has one test official.
- 🧷 The bug of saving at the same time is not pinned by a test, and the test gets around the instability of the weight
  field by typing again.
- ⏳ More than half of the run is waiting for a scheduled job.
- 🧪 The e2e rules have gone through only one project so far; the permissions were not really tested that night.
