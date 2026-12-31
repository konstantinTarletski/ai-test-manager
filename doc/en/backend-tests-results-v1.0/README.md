<!-- file version 2.2.0-dev.1 -->
# 📊 How it was tested and what came out

English | [Русский](../../ru/backend-tests-results-v1.0/README.md)

> 🏁 **In short: it was worth it.** On three projects the tests became 1.7-2.1 times better and found about 125 real
> bugs, while just asking AI to "improve the tests" would, by estimate, have given very little.

The rules and how they work - [DESCRIBE_FLOW.md](../DESCRIBE_FLOW.md).

## 🔬 How it was tested

- 🧪 **Three real projects** - Java backends, from 46,000 to 78,000 lines of their own code. The rules were written on
  one and checked on another right away: the second one showed at once where the rules could be read two ways. The
  third went through on the finished rules.
- 🤖 **A separate AI session on each project.** At the end each one said honestly what came out and whether it was
  worth it → [ai-sessions.md](ai-sessions.md)
- 🔍 **A clean session from outside** - no history, only the rule files. It was watched: would it manage without us →
  [outside-view.md](outside-view.md)
- 📏 **16 quality criteria** - start, "AI alone" (what an "improve the tests" request without the rules would give) and
  with the rules. Plus mutation testing and reverted fixes of past bugs: do the tests really catch errors →
  [test-quality.md](test-quality.md)
- ⏱️ **Time** - by the timestamps of the conversations → [time.md](time.md)

## 🏁 What came out

| Project | Coverage by all tests | Test quality, of 10: start → AI alone → with the rules |
|---|---|---|
| First | 69% → **87%** | 4.5 → 4.9 → **7.7** |
| Second | 67% → **88%** | 4.2 → 4.9 → **7.4** |
| Third | 81% → **92%** | 3.9 → 4.8 → **8.1** |

🔍 [The outside view](outside-view.md): the rules are about **90%** ready - they can be taken as they are.

**What got better:**
- 🐞 **About 125 real bugs** found - and none fixed silently: all are in the project issues lists (they are in the
  project repositories, we do not bring them here), with a test that shows the bug.
- ✅ **The tests no longer lie:** a failure fails the build, "green" tests that checked nothing are fixed.
- 🏗️ **Integration tests - on the real application**, with the real security; the main paths are checked as a chain
  from start to end.

**What is not right yet:**
- 🐢 The tests take longer, and on two projects the integration tests still run only locally, not in CI.
- 🎯 High coverage does not yet mean that a test will notice an error: right now no test catches 1, 3 and 2 mutants of
  12 and 3, 1 and 1 of 5 past bugs ([test-quality.md](test-quality.md)).
- 🧷 The tests became a little more fragile: more checks of exact calls.
