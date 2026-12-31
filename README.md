<!-- file version 2.2.0-dev.1 -->
# 🧪 AI Test Kit

English | [Русский](README.ru.md)

**AI writes the tests. You answer the questions and go home.**

## 🚀 How it works

1. 📂 **You have a project** that needs tests, **but no time and no wish to write them**.
   - backend (Java);
   - frontend (Angular, React);
   - e2e (Playwright).

2. ⚙️ **You download the kit and install it into the project:**
   ```text
   git clone https://github.com/konstantinTarletski/ai-test-manager.git ~/code/ai-test-manager
   cd ~/code/ai-test-manager
   claude
   /tests-install ~/code/my-project frontend
   ```

3. ▶️ **You start the flow** - in a new Claude Code session, in the project folder:
   ```text
   cd ~/code/my-project
   claude
   Write the frontend tests by docs/frontend-test-flow.md
   ```
   🔍 AI makes an analysis: quality 4.0 of 10, coverage 7.8%.

4. 🌙 **You set the goals, answer the questions and leave for the night:**
   ```text
   Norms - as you suggest (the default), permissions granted. I am leaving until the morning.
   ```
   ✅ AI checks everything for about 10 minutes, asks about everything at once and says when you can go.

5. ☀️ **In the morning - the result:** new tests, coverage and quality "before → after", a list of the bugs found.

   > 🛡️ **AI does not touch the application code - it only writes the bugs down.**

   - 🧪 Tests: 106 → **1196**
   - 📈 Coverage: 7.8% → **96.8%**
   - 🎯 Errors put into a copy of the code that the tests catch: 1 of 12 → **11 of 12**
   - ⭐ Test quality: 4.0 → **8.5**
   - 🐞 Issues found in the application: **39**

   The numbers are from a real React project, the second one in the
   [frontend report](doc/en/frontend-tests-results-v2.0/README.md); how we measured - [QUALITY.md](doc/en/QUALITY.md).

📚 More:
- 🚀 [how to install and run it](doc/en/HOW-TO-RUN-KIT.md);
- 📊 [what came out: the reports for all kinds and versions](doc/en/tests-results.md);
- ⚙️ [how it all works](doc/en/DESCRIBE_FLOW.md);
- 📄 [which documents AI keeps](doc/en/PROJECT-STRUCTURE.md);
- 📜 [how the kit appeared and what changed by version](doc/en/HISTORY.md).

## ✅ What you need

- **Claude Code** - AI works in it;
- **Python 3.11 or newer** - for the install and the kit scripts; only the standard library, nothing to install;
- **git**;
- **Linux or WSL** - tested there; the install also takes a Windows path (`C:\CODE\...`);
- **for your own version of the kit** - also Jinja2 3.1 or newer: on Ubuntu and WSL - `sudo apt install python3-jinja2`.

What the project itself needs for the tests - JDK and Gradle, Node, Playwright - is different for every project. If
something is missing, AI says so before the work starts.

## 🧰 Useful skills - can be run on their own

In a project, without a work by the flow:
- 🗝️ `/tests-key-parts docs/key-parts.md` - find the key parts of the system and the main paths
  ([more](doc/en/KEY-PARTS.md));
- ⚠️ `/tests-violations backend <file>` - check the tests against the model rules, what tests should be like
  ([backend](release/backend/backend-test-rules.md), [frontend](release/frontend/frontend-test-rules.md),
  [e2e](release/e2e/e2e-test-rules.md)): what is wrong, where and how many hours it takes to fix
  ([more](doc/en/VIOLATIONS.md));
- 🧪 `/tests-quality backend` - measure the test quality by [16 criteria](release/test-quality-criteria.md) and
  compare it with the last measurement ([more](doc/en/QUALITY.md)).

During a work, at any moment:
- ☀️ `/tests-report` - a report on the screen: how many % are done, when it will be finished, hours, tests, coverage,
  questions to you.

## 🛠️ Not everything suits you - make it your own

- 🧩 Make your own test kind.
- 📏 Make your own model - what tests should be like (**release example:**
  ["Backend tests - how it should be"](release/backend/backend-test-rules.md)).
- 🧭 Make your own flow - how to reach the model (**release example:**
  ["Backend tests - how to reach the goal"](release/backend/backend-test-flow.md)).
- 📦 Build and release: `/ai-build compile`, `/ai-build release 2.1.1`.

👉 More - [how to build your own version](doc/en/BUILD.md).

## 🔭 Plans for version 3.0

1. Go over the form of the plan and the other reports again - make them nicer.
2. Go over the rules of all three kinds again and regroup them: the same structure, handy numbering, above all for
   the groups - the big items, so that we refer mostly to them everywhere.
3. Separate security tests - only for the backend for now, hard and deep, only security. Still deciding
   how: build them into the current flow or make a separate one.

## 📄 License

[Apache 2.0](LICENSE): free to use, change and share, in commercial projects too.
