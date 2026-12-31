<!-- file version 2.2.0-dev.1 -->
# 📊 Frontend tests: how it was tested and what came out

English | [Русский](../../ru/frontend-tests-results-v2.0/README.md)

> 🏁 **In short: it was worth it.** On three projects AI, working by the rules, brought the coverage to 93-99% in an
> evening or a day, the test quality to 8 of 10 (it was 3-4), and found about 90 issues in the application.

The rules - [release/frontend/frontend-test-flow.md](../../../release/frontend/frontend-test-flow.md) and
[release/frontend/frontend-test-rules.md](../../../release/frontend/frontend-test-rules.md). Backend -
[backend-tests-results-v1.0](../backend-tests-results-v1.0/README.md), e2e -
[e2e-tests-results-v2.0](../e2e-tests-results-v2.0/README.md).

## 🔬 How it was tested

- 🧪 **Three real projects** - a frontend on Angular and two on React, from 21,000 to 38,000 lines of their own code. The
  first had no tests, the second had 106, the third 369, of them 151 disabled.
- 🤖 **A clean AI session on each** - no history, only the rule files copied into the project. It started with one line
  and "I am leaving", and at the end said what came out and whether it was worth it → [ai-sessions.md](ai-sessions.md)
- 🔍 **We watched from the outside:** would it manage without us → [outside-view.md](outside-view.md)
- 📏 **16 quality criteria** - before and with the rules. Plus errors in the code and reverted fixes of past bugs: do the
  tests really catch errors → [test-quality.md](test-quality.md)
- ⏱️ **Time** - by the timestamps of the conversations → [time.md](time.md)

## 🏁 What came out

| Project | Tests | Coverage overall | Test quality, of 10: before → with the rules |
|---|---|---|---|
| First, Angular | 0 → **1459** | 0% → **98.9%** | - → **8.0** |
| Second, React | 106 → **1196** | 7.8% → **96.8%** | 4.0 → **8.5** |
| Third, React | 369 → **1413** | 21.7% → **92.6%** | 3.3 → **7.9** |

🔍 [The outside view](outside-view.md): the frontend rules are about **90%** ready - they can be taken as they are.

**What got better:**
- 🐞 **About 90 issues in the application** found, 8 of them high - and none fixed silently: all are in the project
  issues lists (they are in the project repositories, we do not bring them here), with a test that shows the issue.
- 🧭 **All screens of the main paths are checked:** a test renders the real screen, only the requests to the backend are
  fake; roles and rights - on every screen where they change something.
- 🎯 **The tests catch errors:** the last step puts errors into a copy of the code one at a time; after it the tests catch
  almost all of them.
- 🧱 **What every screen has** - the links at the top of the page, the "please wait" sign, the protection from sending
  twice - is checked everywhere, not only where the draw happened to land.
- ⚡ **The whole suite takes from 40 s to a minute and a half;** 10 runs in a row are green, 5 of them in random order.
- 🌙 **Almost without the human:** questions and permissions - before they leave, then - on its own.

**What is not right yet:**
- 🎯 High coverage does not yet mean that a test will notice an error: at the measurement no test catches 3, 1 and 2
  errors of 12 and 3, 2 and 2 of 5 past bugs ([test-quality.md](test-quality.md)).
- 🐢 The tests take longer: it was a few seconds, now it is 40-100 s - most of them render the whole screen.
- 📏 The quality score is given by the same session that wrote the tests.
- 🔗 Moving from screen to screen is checked only by the address, the whole chain - by e2e tests; the backend answers in
  the tests are written by its code but not checked by the backend itself.
- 🔐 The permissions have not really been tested: the sessions ran in modes where Claude Code decides itself or asks
  nothing.
