# 🤖 AI writes backend tests on its own - the rules and what came out of it

## 🚧 Known problems and plans

- It does not always update the documentation correctly - it has to be reminded.
- Some wording needs to be made more precise.
- Reporting - simplify it and put it in order.
- Mutation testing - for every test, not only in the report: a test that a mutant did not break - rewrite it. Now it
  is only an analysis ("5️⃣ Checking quality").

## 📊 What came out

🏁 **Worth it.** On three projects:

- the tests became 1.7 to 2.1 times better;
- about 125 real bugs were found.

How it was tested and all the numbers -
[doc/en/backend-tests-results-v1.0](../../doc/en/backend-tests-results-v1.0/README.md).

## 🌙 Run overnight

Want AI to work on its own - at night or on weekends?

- Give Claude Code permissions: without them it stops at the very first command and waits for an answer.
- What to allow and what to deny - [backend-permissions.md](../backend-permissions.md).
- ⚠️ The list is gathered from three projects, but nobody has yet run it in full overnight.

## 🎯 Why we wrote it

I got three projects: the tests were weak, the coverage so-so. It seemed a quick job - sit down with Claude and fill
in the missing tests.

But already on the first project Claude kept turning the wrong way:
- 📈 it added tests where coverage was easy to gain, not where it mattered;
- ✏️ it rewrote good tests "to make them better";
- 🩹 it fixed the code when a test found a bug - and the bug vanished without a trace.

🔁 I corrected it, we agreed, but with a new session or after the context was compacted everything had to be
explained from scratch.

💡 Then it became clear: what was needed was not one more conversation but one prompt - rules that can be taken and
applied to any project. I wrote them on one project and checked them right away on another. The second project
quickly showed where the rules could be read two ways or did not work, and every such finding went back into the
rules. That is how "quickly fill in the tests" grew into a project of its own.

🚀 **The idea** - make writing tests almost automatic: give the rules and a plan - AI writes, the human checks.

**What matters to me:**
- 🤖 The rules should work on their own, instead of us remembering the agreements.
- 📋 A plan is simple: give a plan, AI does it, everything is clear to both.
- 🪶 Do not overcomplicate the order of work with all kinds of "ifs".
- 🗒️ Clear and detailed reporting: where we are, what is done, what is left and how much it took.

## ⚙️ How it all works

The rules have been tested on three Java projects. The work goes in steps.

### 0️⃣ Finding the key parts of the system

Before touching the tests, AI goes through the project and makes a list of key parts - `docs/key-parts.md` (how -
skill [`/tests-key-parts`](../skills/tests-key-parts/SKILL.md)):
- 🧩 the parts of the system and their importance - critical, major, minor;
- 📍 where each one is in the code: screen, REST request, `Class.method`;
- 🛤️ the main paths of the user through these parts.

The list is needed for two things:
- ⭐ what to test first - critical before everything else;
- 📊 coverage of key parts - it has its own norm, and without the list it cannot be counted.

👥 The list is confirmed by the team - an analyst or the team lead, not AI. We rebuild it when files from the table
have changed or a new entry point into the system has appeared.

### 1️⃣ Looking at what there is

First we touch nothing:
- 🔍 we check all tests against the rules;
- 📊 we measure coverage - separately for unit and integration tests, business logic and key parts of the system;
- 🧬 we measure test quality: 16 criteria and mutation testing - we compare at the end (step 5).

The result is the **first report**: where the tests break the rules, how many hours fixing will take and whether the
goal can be reached at all. These numbers are the starting point: everything we do later is compared with them.

### 2️⃣ Agreeing

Projects differ, so we review the rules together:
- ➖ something is relaxed for the project - for example, the coverage norm, if it cannot be reached;
- ➕ something is added or changed.

📝 We write the agreements down in the main test file of the project - `docs/tests/backend-testing.md`, sections "Rule
differences" and "Agreements" - so that we do not have to recall them a week later.

### 3️⃣ Putting what there is in order

We write no new tests yet, so that we do not have to rework them for the new structure later. In order:
1. 🔧 **Broken** - failing, disabled and unstable tests are fixed at once.
2. ✅ **Correctness** - duplicates are marked for deletion, a test on the wrong level is moved, a test that checks
   nothing is fixed.
3. 🗂️ **Structure** - names and packages, then shared helpers and base classes, then data files (CSV, JSON), then
   test data.
4. 🧹 **Everything else** - personal data in tests is made up, integration tests go through the real application and
   the real security, external systems - as mocks.

### 4️⃣ Adding coverage

Only now - new tests:
- 🛡️ first for the findings of the security check - of high and medium severity;
- 🧪 then unit tests, integration tests and the rest (SQL, scheduled jobs);
- ⭐ key parts of the system first: if time runs out, the important part is already done.

### 5️⃣ Checking quality

All steps are done - we measure test quality once more, with the same yardstick as at the beginning:
- 📏 16 criteria: before and with the rules; what got worse - we highlight it;
- 🧬 mutation testing of key classes and reverting fixes of past bugs: whether the tests really catch errors.

This is only an analysis: tests that a mutant did not break are not rewritten. The result -
`docs/tests/backend-testing-quality.md`.

### 🐞 If a test found a bug

We do not fix the code: the test pins how the system works now, and the bug goes to the **project issues list** -
`docs/project-issues-backend.md`, with a link to the test. The most critical are on top, each has the risk and how
many hours the fix with AI will take.

### 📖 Terms

We had to write down what business logic, a key part of the system and a main path are - otherwise everyone counts
coverage in their own way. 📗 Terms - [terms.md](../terms.md) (in the project - `docs/terms.md`).

### 🗒️ Reporting

All the work is one big plan in steps. We cut it into small plans of **3-4 h of work with AI**: AI keeps a piece of
that size in its head as a whole.

| Document | File | Example | What is in it |
|---|---|---|---|
| 🏠 Main file | `docs/tests/backend-testing.md` | one per project, without a date | where we are now: coverage at the start, now and the goal; what is done, what is left; what we agreed on |
| 📋 Plan | `docs/tests/backend-testing-plan-<date>.md` | `backend-testing-plan-2026-11-30.md` - active;<br>`...-2026-11-24-success.md` - finished;<br>`...-2026-11-20-invalid.md` - replaced;<br>`...-2026-11-30-2.md` - the second of the day | what we are doing now: rows with ticks, how many hours we expected to spend and how many it actually took |
| ⚠️ Violations report | `docs/tests/backend-testing-violations-<date>.md` | `backend-testing-violations-2026-11-26.md` - active;<br>`...-2026-11-13-invalid.md` - replaced | the first one - and a new one if violations appear again |
| 🐞 Project issues list | `docs/project-issues-backend.md`;<br>of several parts - `docs/project-issues-common.md` | "No permission check on the report export. Criticality: high. Fix with AI: 2 h. Tests: `ReportExportITest`" | bugs found by the tests and by code checks - by criticality, with the risk and the hours to fix; tests marked for deletion |
| 🧪 Test quality | `docs/tests/backend-testing-quality.md` | one per project: at the start and when everything is done | 16 criteria, mutation testing, reverting fixes of past bugs; what to do next |

🧰 The documents are kept by Claude Code skills - one per document, shared by all test kinds. The flow tells the
skill where the file is:
- `/tests-plan` - the plan;
- `/tests-violations` - the violations report;
- `/tests-main` - the main file;
- `/tests-issues` - the project issues list;
- `/tests-key-parts` - the key parts of the system;
- `/tests-quality` - test quality.

File names, renames, "Total" and the order of issues by criticality are worked out by the script
[tools/test-docs.py](../../tools/test-docs.py) - the same way in any project.

🔄 Before a commit - a full build, a coverage measurement and an entry in the main file. A plan is finished - we mark
it as finished and take the next one from what is left. A new session opens the main file and the plan and continues
from the same place.
