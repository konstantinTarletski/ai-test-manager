<!-- file version 2.2.0-dev.1 -->
# 📁 Structure in the project: what is where

English | [Русский](../ru/PROJECT-STRUCTURE.md)

Where the kit files and the test documents are in the project after the install. The layout is one for the whole
project, it is chosen at the install:
- **by folders** - each test kind in its own folder; for several kinds;
- **flat** - everything right in the documents folder; for one kind, when the test documents are in the repository of
  that part (**example:** only the backend).

A kind is added to a flat layout → the install suggests laying things out by folders: it moves the documents itself and
fixes the links.

The documents folder is `docs/` by default, another one is named at the install. Where each document is in this
project - in its `docs/documents.md`.

## By folders

**Example** - backend and frontend:
```text
 project/
 ├── .claude/skills/tests-*        links to docs/skills/tests-* - so that Claude Code finds the skills
 └── docs/
     ├── documents.md               where each test document is           ┐
     ├── terms.md                   terms                                │
     ├── test-quality-criteria.md   16 quality criteria                  │ kit files - common
     ├── skills/tests-*/            skills                               │
     ├── tools/                     scripts                              ┘
     │
     ├── key-parts.md               key parts of the whole system        ┐ kept by AI - common
     ├── project-issues-common.md   issues of several parts at once      ┘
     │
     ├── backend/
     │   ├── backend-test-flow.md              order of work              ┐
     │   ├── backend-test-rules.md             what tests should be like  │ kit files - of the kind
     │   ├── backend-test-quality-method.md    how to measure quality     │
     │   ├── backend-permissions.md            permissions, night work    ┘
     │   │
     │   ├── backend-testing.md                main file                  ┐
     │   ├── project-issues-backend.md         issues the tests found     │
     │   ├── backend-testing-quality-2026-12-22.md   quality: measurement │ kept by AI - of the kind
     │   └── backend-work-1-2026-12-22/        work folder                │
     │       ├── plan-2026-12-22.md            plan                       │
     │       └── violations-2026-12-22.md      violations report          ┘
     │
     └── frontend/                             the same for the frontend
```

## Flat

**Example** - only the backend:
```text
 project/
 ├── .claude/skills/tests-*        links to docs/skills/tests-*
 └── docs/
     ├── documents.md, terms.md, test-quality-criteria.md, skills/, tools/       kit files - common
     ├── backend-test-flow.md, backend-test-rules.md,                            kit files - of the kind
     │   backend-test-quality-method.md, backend-permissions.md
     ├── key-parts.md, project-issues-common.md                                  kept by AI - common
     ├── backend-testing.md                    main file                         ┐
     ├── project-issues-backend.md             issues the tests found            │
     ├── backend-testing-quality-2026-12-22.md quality: measurement              │ kept by AI - of the kind
     └── backend-work-1-2026-12-22/            work folder                       │
         ├── plan-2026-12-22.md                plan                              │
         └── violations-2026-12-22.md          violations report                 ┘
```

The same files, only without the kind folder: the flow is `docs/backend-test-flow.md`, not
`docs/backend/backend-test-flow.md`.

What is in each document and when it appears - [DESCRIBE_FLOW.md → Documents](DESCRIBE_FLOW.md#documents).
