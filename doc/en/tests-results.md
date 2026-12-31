<!-- file version 2.2.0-dev.1 -->
# 📊 What came out: the reports

English | [Русский](../ru/tests-results.md)

How the kit worked on real projects - by test kind, a report per version.

We measure test quality the same way everywhere - [16 criteria, errors in the code, past bugs](QUALITY.md).

| Kind | Report | Projects | Test quality | Coverage | Found |
|---|---|---|---|---|---|
| Java (backend) | [v1.0](backend-tests-results-v1.0/README.md) | 3 | 3.9-4.5 → 7.4-8.1 of 10 | 67-81% → 87-92% | about 125 real bugs |
| Frontend | [v2.0](frontend-tests-results-v2.0/README.md) | 3: Angular and React | 3.3-4.0 → 7.9-8.5 of 10 | 0-22% → 93-99% | about 90 issues in the application |
| e2e | [v2.0](e2e-tests-results-v2.0/README.md) | 1: Angular | 7.1 → 8.1 of 10 | 0 → 4 of 4 main paths | 2 real backend bugs |

> 🔭 **Plans:** e2e tests on two more projects, then correct this table.
