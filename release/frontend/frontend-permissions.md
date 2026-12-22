<!-- file version 2.0-dev.10 -->
# 🔐 Permissions for the frontend: so that it works without questions

Without permissions Claude Code asks about every command, and the step-by-step work stands still until the human
answers. Below - what to allow so that AI writes frontend tests on its own, and what to deny.

⚠️ Gathered from the backend and e2e, not yet used on the frontend; this set as a whole has not been tested yet.

Where: `.claude/settings.json` of the project (shared, in git) or `.claude/settings.local.json` (your own, not in
git). Permissions - in `permissions.allow`, denials - in `permissions.deny`; a denial is stronger than a permission.

## 1. Basic: AI writes frontend tests, a human commits

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "additionalDirectories": ["<part repository>"],
    "allow": [
      "Bash(npm ci)", "Bash(npm test*)", "Bash(npm run *)", "Bash(npx vitest *)", "Bash(npx jest *)",
      "Bash(python3 -I */tools/frontend-coverage.py *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(python3 -I */tools/test-docs.py *)",
      "Edit(/<part repository>/**)", "Write(/<part repository>/**)"
    ]
  }
}
```

- `acceptEdits` - file edits without asking: tests, test helpers, runner settings, test documents.
- `npm ci` - dependencies; `npm test`, `npx vitest`, `npx jest` - tests and coverage; `npm run *` - the build and other scripts
  from `package.json`. The tests get their own `test` script in `package.json` (**example:** Angular - `ng test`).
- A new test dependency (`npm install -D ...`) - once, with the human's permission: the command is not in `allow`.
- `frontend-coverage.py` - coverage numbers from the runner's report: overall, logic, key parts.
- git - read only: history, diffs, the files of a commit.
- `test-docs.py` - test documents: names, renames, the "Total" of a plan.
- The repository is on a Windows disk and the work goes from WSL -> the same for Windows git:
  `Bash(cmd.exe /c "git status*)` and so on.
- `additionalDirectories`, `Edit`, `Write` - the part repository is outside the folder the session runs in (for
  example, linked into `project-repos/`): without them every edit there asks. The path is absolute, both: through the
  link and the real one (`readlink -f`).

## 2. Quality analysis: mutation testing

```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)",
"Bash(python3 -I */tools/mutation-check.py *)", "Bash(python3 -I */tools/frontend-testmetrics.py *)"
```

- A clone for each point and a switch to its commit. `checkout` - only in the clones: in the working copy it would
  change the branch.
- The analysis scripts: metrics from git; mutation testing - one mutant at a time, a test run, counting the caught
  ones; in the clone - `npm ci`.

## 3. Without a human: at night or on weekends

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Commits to the working branch after all tests and the frontend build. Push - always the human.
- In the daytime, when the human is around, better not to give these two: a commit is a checkpoint.

## 4. Deny

```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)"
]
```

- Push, rollback and deletion - only the human.
- `.env` - secrets, AI does not read them.

## What not to give

- `Bash(npx *)`, `Bash(npm install *)`, `Bash(curl *)`, `Bash(python3 *)` as a whole - that is any program, any
  package or any request to the outside. Allow one command at a time, as above.
- Write access to the tracker and the wiki - only on the human's request.
