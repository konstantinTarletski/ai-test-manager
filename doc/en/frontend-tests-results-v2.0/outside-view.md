<!-- file version 2.2.0-dev.1 -->
# 🔍 From the outside: a new session

English | [Русский](../../ru/frontend-tests-results-v2.0/outside-view.md)

← [How it was tested and what came out](README.md)

To check whether the frontend rules work without us, clean sessions worked on three projects - with no history, only the
rule files copied into the project. We watched from the outside.

| Project | Stack and old tests | How long it ran |
|---|---|---|
| First | Angular 22, Vitest; no tests | about 2 h, the measurement and improvements - another 3.5 h |
| Second | React 19, Jest 30; 106 tests | about 3 h 15 min |
| Third | React 19, Jest 30; 369 tests, 151 disabled | about 7 h 15 min |

🔭 **How we watched:**
- Read its documents: the main file, the plans, the quality score, the issues list.
- A script took a snapshot of the repositories every 10 minutes: commits, new files, changes of the application code and
  of the kit files. 15 minutes without changes - check, 3 hours - stop.
- Checked its commits: the application code is not touched, no secrets, the push is left to the human.
- Counted the tests ourselves: without a check, only "not empty", `skip` and `only`.

👀 **What we noticed:** the rules worked on three different projects. The holes - in the work without the human, in the
order of the measurement and in the kit scripts made for Java - were fixed between the sessions.

📋 **Observations:**
- Understood the goal, the work order and where to stop without a retelling - very good.
- Went through all steps in an evening or a day: 1200-1460 tests, coverage 93-99%, the key parts at the norm - very good.
- A test renders the real screen, only the requests to the backend are fake; a screen opens with one or two lines - very
  good.
- Found 28, 39 and 24 issues in the application; did not touch the code, the issues are pinned by tests - very good.
- The measurement is honest: the errors and the past bugs for it were chosen before the tests that could have been fitted
  to them. The test quality is about 8 of 10 - very good.
- The last step found what coverage hides: at 89-99% the tests missed from every fourth to almost every second error;
  after it they catch almost all - very good.
- Before the human left, it asked all questions at once, each with a recommended option - good.
- Where the rules were silent - a reasonable option, the difference or the finding goes into the main file, and the work
  goes on - good.
- Found its own slips itself and wrote them into the report: an overwritten test file, an incomplete commit, a hidden
  console - good.
- 10 runs in a row are green, 5 of them in random order - good.
- The estimates in hours are 3-7 times larger than the actual time - bad.
- Stopped because of holes in the rules: waited a night for a "yes" to the measurement, stopped in the middle of a step
  and at "95%" - bad.
- Started the measurement before the step had reached its goal, then finished the step and measured again - bad.
- The quality score is given by the same session that wrote the tests - debatable.
- The third one read the test documents of the neighbouring projects and took decisions from there: the session is no
  longer quite clean - debatable.

🏁 **Bottom line:** the frontend rules are about 90% ready - they can be taken as they are. To improve: the measurement -
by a new session; the permissions have not really been tested even once.
