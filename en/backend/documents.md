# Document rules

The AI part - where the documents about the project as a whole live. The code - in the repositories of the parts
(backend, frontend, e2e).
- There is a separate repository for AI -> the AI part is that repository; the repositories of the parts are in it as
  links in `project-repos/`.
- There is no separate one -> the AI part is `docs/` of the repository with the code; the AI part and the repository
  of the part are then one and the same `docs/`.

## 1. What lives where

**AI part, `docs/`** - what is about the project as a whole:

| File | What is in it |
|---|---|
| `documents.md` | document rules - this file |
| `terms.md`, `key-parts-flow.md`, `backend-test-flow.md`, `backend-test-rules.md` | project rules: terms, the key parts flow, the flow and the target for backend tests |
| `key-parts.md` | key parts of the system - the result of `key-parts-flow.md` |
| `project-issues.md` | issues of the AI part itself and of several parts at once |
| `tests/README.md` | rules for all test plans and links to the plans of the parts |
| `project-audits/` | project audits: `audit-report-<YYYY-MM-DD>.md` |

**Repository of a part, `docs/`** - what is about this part:

| File | What is in it |
|---|---|
| `tests/backend-testing.md` | main file - `backend-test-flow.md -> 3. Main file and violations report -> 3.2` |
| `tests/backend-testing-plan-<YYYY-MM-DD>.md` | work plan, one is valid; finished ones - `...-success.md`, replaced ones - `...-invalid.md` - `backend-test-flow.md -> 4. Plan and work -> 4.3` |
| `tests/backend-testing-violations-<YYYY-MM-DD>.md` | violations report, one is valid; replaced ones - `...-invalid.md` - `backend-test-flow.md -> 3. Main file and violations report -> 3.1` |
| `tests/backend-testing-quality.md` | test quality: at the start and when everything is done - `backend-test-flow.md -> 5. Checking quality` |
| `tests/frontend-testing.md`, `tests/e2e-testing.md` | test plan of the frontend and of e2e |
| `project-issues.md` | issues of this part; a `Tests:` line - the test that pins the issue; tests to delete |

**Project issues:**
- An issue of one part -> in the `project-issues.md` of that part: backend - in the backend, frontend - in the
  frontend, e2e - in e2e.
- In the AI part - issues of the AI part itself and issues of several parts at once (two or all three: backend,
  frontend, e2e); at the top - links to the `project-issues.md` of the backend, the frontend and e2e.
- The issues file always exists, in every part and in the AI part; no issues -> "None found, checked <YYYY-MM-DD>".

**Test plans:**
- The plan and the reports of a part -> in `tests/` of that part: backend - in the backend, frontend - in the frontend,
  e2e - in e2e.
- In the AI part - `tests/README.md`: rules for all plans and links to `tests/` of the backend, the frontend and e2e.
