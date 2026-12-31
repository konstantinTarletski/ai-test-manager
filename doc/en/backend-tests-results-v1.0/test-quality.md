<!-- file version 2.2.0-dev.1 -->
# 🧪 Test quality

English | [Русский](../../ru/backend-tests-results-v1.0/test-quality.md)

← [How it was tested and what came out](README.md)

Coverage grew on all three projects - in short in [README.md](README.md), by session - in
[ai-sessions.md](ai-sessions.md) ("What came out"). But coverage only says which code the tests run. Here - whether
the tests really got better and whether the work was worth it. Three points on each project:
- **start** - the tests at the start of the work;
- **AI alone** - what would have come out if AI were just asked to "improve the tests", without the rules (an
  estimate, not a measurement);
- **with the rules** - the tests now.

Score - from 1 to 10: 1-2 bad, 5 normal, 9-10 a model. The total - the sum of all 16 criteria,
of 160.

What the 16 criteria are - [test-quality-criteria.md](../../../release/test-quality-criteria.md), where the numbers come from -
[release/backend/backend-test-quality-method.md](../../../release/backend/backend-test-quality-method.md).
The result - [README.md](README.md).

📊 **Scores** (start / AI alone / with the rules):

| # | Criterion | First project | Second project | Third project |
|---|---|---|---|---|
| 1 | Structure | 5 / 5 / 8 | 4 / 5 / 8 | 5 / 5 / 9 |
| 2 | Order | 6 / 6 / 8 | 6 / 6 / 6 | 6 / 6 / 9 |
| 3 | Run time | 7 / 7 / 6 | 6 / 6 / 5 | 6 / 6 / 5 |
| 4 | Clarity | 7 / 7 / 8 | 5 / 6 / 7 | 5 / 6 / 8 |
| 5 | Ease of change | 6 / 6 / 6 | 5 / 5 / 5 | 5 / 5 / 6 |
| 6 | Ease of a new test | 5 / 5 / 8 | 5 / 5 / 8 | 5 / 5 / 8 |
| 7 | No empty tests | 5 / 5 / 9 | 5 / 6 / 8 | 3 / 5 / 9 |
| 8 | Real bugs | 1 / 3 / 9 | 1 / 3 / 9 | 1 / 3 / 9 |
| 9 | Stability | 7 / 7 / 8 | 6 / 6 / 8 | 4 / 5 / 8 |
| 10 | Build honesty | 5 / 5 / 6 | 2 / 4 / 9 | 2 / 4 / 7 |
| 11 | Close to real | 5 / 5 / 8 | 4 / 4 / 8 | 3 / 4 / 9 |
| 12 | Important checked | 3 / 4 / 9 | 2 / 3 / 5 | 2 / 3 / 9 |
| 13 | Security | 2 / 3 / 8 | 2 / 3 / 8 | 2 / 3 / 9 |
| 14 | Tests catch errors | 3 / 4 / 9 | 7 / 7 / 8 | 5 / 6 / 8 |
| 15 | Real past bugs | 4 / 4 / 4 | 6 / 6 / 8 | 8 / 8 / 8 |
| 16 | What next is clear | 1 / 3 / 9 | 1 / 3 / 9 | 1 / 3 / 9 |
| | **Total, of 160** | **72 / 79 / 123** | **67 / 78 / 119** | **63 / 77 / 130** |
| | **Average, of 10** | **4.5 / 4.9 / 7.7** | **4.2 / 4.9 / 7.4** | **3.9 / 4.8 / 8.1** |

Working time - [time.md](time.md).

💬 **Explanations:**
- **First project.** The unit tests were not bad even at the start. The rest grew: 45 "green" tests that checked
  nothing are fixed; requests go through the real security; all 6 main paths are checked as a chain; about 30 real
  bugs in the issues list. Mutation testing: of 12 mutants the tests at the start caught 3, now 11; of 5 reverted
  fixes of past bugs they catch 2, both at the start and now. Worse: the integration tests are still not in CI, the
  full build takes longer.
- **Second project.** Honesty gained the most: 10 failing and 6 disabled tests hid behind a green build, now a failure
  fails the build. Integration tests - on the real application, about 47 real bugs. Worse: test names in two styles
  mixed together, only 2 main paths of 8 are checked as a chain, CI takes twice as long.
  Mutation testing: of 12 mutants the tests at the start caught 8, now 9; of 5 reverted fixes of past bugs they
  caught 3, now 4. The old integration tests were unstable: they started the application on one fixed port, and
  every other run failed as a whole.
- **Third project.** The biggest jump: 61 failing tests hid behind a green build, 83 tests checked only "not empty"
  or "answer 200", the integration tests mocked the project's own services. Now everything is on the real
  application, all 10 main paths - as a chain, about 48 real bugs. Mutation testing: of 12 mutants the tests at the
  start caught 6, now 10. Of 5 reverted fixes of past bugs they catch 4, both at the start and now: their tests were
  written together with the fix. Worse: a full build takes about 30 minutes, the integration tests are not in CI.
- **"AI alone"** - an estimate, not a measurement. Without the rules AI adds tests where coverage is easy to raise,
  usually leaves old weak and disabled tests alone, fixes a bug it finds in the code - and the bug disappears without
  a trace, keeps the result in the conversation. So "AI alone" is a little above "start", but far from "with the
  rules".

🔧 **What else to do:**
- integration tests - into CI;
- the bugs found - with the team and the client, access rights and data first;
- mutation testing of the key classes - as a regular check, not only coverage;
- speed up the full build;
- the list of key parts - confirm with the team.
