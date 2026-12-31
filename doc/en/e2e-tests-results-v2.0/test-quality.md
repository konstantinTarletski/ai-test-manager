<!-- file version 2.2.0-dev.1 -->
# 🧪 Test quality

English | [Русский](../../ru/e2e-tests-results-v2.0/test-quality.md)

← [How it was tested and what came out](README.md)

The coverage of the main paths grew from 0 to 4 of 4 - in short in [README.md](README.md). But coverage only says which
paths the tests go through. Here - whether the tests themselves are good and whether they catch errors. There were no tests
at the start, so there is no "before" point. Two points:
- **with the rules** - the measurement when AI had gone through all steps of the rules
  ([release/e2e/e2e-test-flow.md](../../../release/e2e/e2e-test-flow.md) → "4. Checking quality"); by the rules the work
  ends here;
- **after the improvements** - the tests now: at the human's request AI spent three more plans fixing what the measurement
  had found; the rules do not require such a step.

Score - from 1 to 10: 1-2 bad, 5 normal, 9-10 a model. The total - the sum of all 16 criteria, of 160.

What the 16 criteria are - [test-quality-criteria.md](../../../release/test-quality-criteria.md), where the numbers come
from - [release/e2e/e2e-test-quality-method.md](../../../release/e2e/e2e-test-quality-method.md).

📊 **Scores** (with the rules / after the improvements):

| # | Criterion | Score | Why now |
|---|---|---|---|
| 1 | Structure | 7 / 9 | every screen of the main paths has its own page class, the tests have no locators of their own, the login - once per run |
| 2 | Order | 7 / 8 | all 20 names - by the path and the result; filling in a form and the start of a report test - one helper each |
| 3 | Run time | 8 / 8 | the whole suite - 45-70 s in 3-4 threads, more than half is waiting for a scheduled job; the environment from scratch - about 2 min |
| 4 | Clarity | 9 / 9 | the names say the path and the result, 65 steps by the steps of the path; a failed test has a screenshot, a video and a trace |
| 5 | Ease of change | 7 / 8 | 93% of the locators - by role, label, text or test id of the component library; 12 by CSS, each says why |
| 6 | Ease of a new test | 8 / 8 | the login is ready, data - through the API on behalf of the user, the second role - by a fixture |
| 7 | No empty tests | 8 / 8 | every test checks what the user sees: rows, values, statuses, messages; two smoke tests are weaker |
| 8 | Real bugs | 4 / 6 | 2 backend bugs (the second one - during the improvements) and 2 issues of the environment and a screen; one is pinned by a test |
| 9 | Stability | 6 / 7 | 12 full runs from scratch, 3 random failures: the external login service and the weight field; after the fix 5 in a row are green |
| 10 | Honest result | 8 / 8 | no test retries, `skip` and `only`; but the weight is typed into the field again until the field keeps it |
| 11 | Close to real | 8 / 8 | the real frontend, backend, database and login; mocks only for external systems; the scheduled job - once a minute, not once a month |
| 12 | Important checked | 9 / 9 | 4 of 4 main paths through the screens from start to end, with the main errors |
| 13 | Security | 3 / 6 | the client does not open someone else's warehouse and someone else's waybill by the address; the rights of the official by the kind of warehouse are not checked |
| 14 | Tests catch errors | 8 / 10 | 10 breakages of 10 caught, with the rules - 8 |
| 15 | Would catch past bugs | 4 / 8 | 4 reverted fixes of 5 caught, with the rules - 2 |
| 16 | What next is clear | 9 / 9 | the main file: coverage, steps, "Next", agreements; the issues lists; the quality file |
| | **Total, of 160** | **113 / 129** | |
| | **Average, of 10** | **7.1 / 8.1** | |

Working time - [time.md](time.md).

🔨 **Breakages - criterion 14.** 10 small errors, one at a time in a clone: the environment is rebuilt, the whole suite is
run, the error is removed. In the backend - a field boundary, an access check, the calculation of the balance, sending a
report, the status of a message; where they meet - a field name in the answer, the text of a validation message; in the
frontend - a button, a field, the history of corrections. With the rules 8 were caught: no test opened someone else's
waybill, and the status test checked a row that the screen had changed itself. Now all 10 are caught.

↩️ **Reverting past bugs - criterion 15.** 5 fixes from the history: 3 in the frontend, 2 in the backend. With the rules 2
were caught, now - 4: tests were added for releasing goods from the balance and for a waybill from an external document. One
fix is not caught: its job is switched off in the environment, the backend tests check it.

💬 **Explanations:**
- **With the rules - 7.1.** The weak places: security (3), bugs found (4), past bugs (2 of 5), breakages (8 of 10).
- **Improvements - three plans in a night, at the human's request.** By the rules the final measurement is only an
  analysis, the tests are not rewritten after it. But the human asked before leaving to do as much as possible in the
  night, and AI took what the measurement had found: the client's access to other people's data, the status from the
  server, moving the checks from the tests into the page classes, releasing goods from the balance, a waybill from an
  external document. A second backend bug was found. After each plan the changed criteria were measured again: 7.1 → 7.7 →
  7.9 → 8.0, after the stability check - 8.1. It took about 2 h.
- **Stability.** 10 repeats of every test did not fit: a warehouse has one report a month, the report test needs a new
  environment. Instead of them - 12 full runs from scratch and 18 parallel runs of the form tests.

🔧 **What else to do:**
- security: an official who is not allowed a kind of warehouse - a second test official is needed;
- the bug of saving at the same time - pin it by a backend integration test with two parallel saves;
- the extra digit in the weight field - find the cause in the frontend, remove the workaround from the test;
- the client's smoke test on the shared environment only gets as far as the overview: the test company has no warehouses
  there.
