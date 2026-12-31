<!-- file version 2.2.0-dev.1 -->
# 🔍 From the outside: a new session

English | [Русский](../../ru/backend-tests-results-v1.0/outside-view.md)

← [How it was tested and what came out](README.md)

To check whether the rules work without us, a clean session worked on the second and third project - with no history,
only the rule files. On the second it put the test documents in order and went on writing tests by the plan, on the
third it started from scratch. We watched from the outside.

🔭 **How we watched:**
- Read its documents: the main file, the plans, the questions, the project issues.
- A script took a snapshot of the repositories every 15 minutes: commits, changed files, plan rows. Application code
  touched - alarm; 3 hours without changes - stop.
- Checked its commits: the application code is not touched.

👀 **What we noticed:** the rules had holes - the holes were fixed.

📋 **Observations:**
- Understood the target, the work order and where to stop without a retelling - very good.
- Went through all steps to the end: on the second project in two days, on the third from scratch - very good.
- Found errors in the documents that we had missed - very good.
- Did not touch the code, bugs - to the project issues, the commit - left to the person - very good.
- Where the rules were silent - a question into a file, a reasonable option and the work goes on - good.
- When a violation was pointed out - found the rule itself, admitted it and fixed it - good.
- The first estimates many times larger than the actual time - bad.
- Stopped on a question and waited 2.5 days for an answer - bad.
- Explained its own stop wrongly: "the computer went to sleep", while it was working - bad.

🏁 **Bottom line:** the rules are about 90% ready - they can be taken as they are. Record keeping is worth improving: the
same numbers lie in several documents.

