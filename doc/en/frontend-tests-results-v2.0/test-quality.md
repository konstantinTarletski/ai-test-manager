<!-- file version 2.2.0-dev.1 -->
# 🧪 Test quality

English | [Русский](../../ru/frontend-tests-results-v2.0/test-quality.md)

← [How it was tested and what came out](README.md)

Coverage grew on all three projects - in short in [README.md](README.md), by session - in
[ai-sessions.md](ai-sessions.md) ("What came out"). But coverage only says which code the tests go through. Here -
whether the tests themselves are good and whether they catch errors. Two points on each project:
- **before** - the tests at the start of the work; the first project had no tests, so there is no such point;
- **with the rules** - the measurement when AI had gone through all steps of the rules
  ([release/frontend/frontend-test-flow.md](../../../release/frontend/frontend-test-flow.md) → "4. Checking quality"); on
  the third one - the repeated measurement after the rest was finished (the first one - 7.6).

Score - from 1 to 10: 1-2 bad, 5 normal, 9-10 a model. The total - the sum of all 16 criteria, of 160.

What the 16 criteria are - [test-quality-criteria.md](../../../release/test-quality-criteria.md), where the numbers come
from - [release/frontend/frontend-test-quality-method.md](../../../release/frontend/frontend-test-quality-method.md).

📊 **Scores** (before / with the rules):

| # | Criterion | First project | Second project | Third project |
|---|---|---|---|---|
| 1 | Structure | - / 9 | 4 / 9 | 3 / 7 |
| 2 | Order | - / 8 | 4 / 9 | 3 / 8 |
| 3 | Run time | - / 8 | 9 / 8 | 8 / 7 |
| 4 | Clarity | - / 8 | 6 / 8 | 5 / 7 |
| 5 | Ease of change | - / 8 | 4 / 8 | 3 / 7 |
| 6 | Ease of a new test | - / 8 | 3 / 9 | 2 / 8 |
| 7 | No empty tests | - / 9 | 7 / 9 | 8 / 9 |
| 8 | Real bugs | - / 8 | 1 / 9 | 1 / 9 |
| 9 | Stability | - / 9 | 6 / 10 | 5 / 8 |
| 10 | Honest result | - / 9 | 9 / 9 | 2 / 8 |
| 11 | Close to real | - / 8 | 4 / 8 | 3 / 8 |
| 12 | Important checked | - / 8 | 1 / 8 | 2 / 9 |
| 13 | Security | - / 8 | 2 / 8 | 1 / 8 |
| 14 | Tests catch errors | - / 7 | 1 / 9 | 3 / 8 |
| 15 | Would catch past bugs | - / 4 | 1 / 6 | 1 / 7 |
| 16 | What next is clear | - / 9 | 2 / 9 | 3 / 9 |
| | **Total, of 160** | **- / 128** | **64 / 136** | **53 / 127** |
| | **Average, of 10** | **- / 8.0** | **4.0 / 8.5** | **3.3 / 7.9** |

🔨 **Do they catch errors** - criteria 14 and 15: errors in the code and reverted fixes of past bugs, one at a time in a
copy of the code, after each - all tests. The errors were chosen before the tests that could have been fitted to them.

| What | First project | Second project | Third project |
|---|---|---|---|
| Errors in the code, caught of 12 | - → 9 | 1 → 11 | 3 → 10, new errors of the repeated measurement |
| Past bugs, caught of 5 | - → 2 | 0 → 3 | 0 → 3, new past bugs of the repeated measurement |
| The last step: errors one at a time, caught after it | there was no such step yet | 405 of 461 | 47 of 50 |

Working time - [time.md](time.md).

💬 **Explanations:**
- **First project.** The weak places are the past bugs (2 of 5) and the errors in the code (9 of 12). After the
  measurement the tests were improved: the errors of the measurement - 12 of 12; of 60 past fixes that are still in the
  code 44 are caught, another 13 change nothing today. The second measurement, on 44 random errors, - 29. The rules had
  no last step then.
- **Second project.** The important, security and catching errors grew the most: of 12 errors in the code the tests at
  the start caught 1, now 11. Worse - the run time: 7 → 40 s.
- **Third project.** Half of the tests were disabled, 22 were failing - the honesty of the result 2 → 8. The measurement
  was started before step 4 had reached its goal; after the rest was finished - a repeated measurement on new errors
  chosen before the new tests: 7.6 → 7.9. Worse - the run time: 4-6 → 33-40 s.

🔧 **What else to do:**
- the measurement - by a new session: the scores for clarity and ease of change are given by the one who wrote the tests;
- the errors and past bugs not caught at the measurement - tests in a new round;
- the issues of the application from the lists - the human decides, the high ones first.
