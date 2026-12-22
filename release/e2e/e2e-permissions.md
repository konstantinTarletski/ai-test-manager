<!-- file version 2.0-dev.10 -->
# 🔐 Permissions for e2e: so that it works without questions

Without permissions Claude Code asks about every command, and the step-by-step work stands still until the human
answers. Below - what to allow so that AI writes e2e tests on its own, and what to deny.

⚠️ Being gathered while working on the first project; this set as a whole has not been tested yet.

Where: `.claude/settings.json` of the project (shared, in git) or `.claude/settings.local.json` (your own, not in
git). Permissions - in `permissions.allow`, denials - in `permissions.deny`; a denial is stronger than a permission.

## 1. Basic: AI writes e2e tests, a human commits

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "additionalDirectories": ["<part repository>"],
    "allow": [
      "Bash(npm ci)", "Bash(npm test*)", "Bash(npm run *)", "Bash(npx playwright *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(docker ps*)", "Bash(docker images*)", "Bash(docker logs *)", "Bash(docker compose *)",
      "Bash(*/local-stand/up.sh*)", "Bash(*/local-stand/test.sh*)",
      "Bash(python3 -I */tools/test-docs.py *)",
      "Edit(/<part repository>/**)", "Write(/<part repository>/**)"
    ]
  }
}
```

- `acceptEdits` - file edits without asking: tests, page classes, test documents.
- `npm ci` - test dependencies; `npx playwright *` - run, report, browsers; `npm run *` - scripts from `package.json`.
- git - read only: history, diffs, the files of a commit.
- `docker compose *` - start, stop and look at the own environment, run the tests in a container.
- `up.sh` - the environment script: build and start everything with one command; the backend and the frontend are
  built inside Docker.
- `test.sh` - run the tests in the Playwright container on the started environment.
- `test-docs.py` - test documents: names, renames, the "Total" of a plan.
- The repository is on a Windows disk and the work goes from WSL -> the same for Windows git:
  `Bash(cmd.exe /c "git status*)` and so on.
- `additionalDirectories`, `Edit`, `Write` - the part repository is outside the folder the session runs in (for
  example, linked into `project-repos/`): without them every edit there asks. The path is absolute, both: through the
  link and the real one (`readlink -f`).

## 2. Quality analysis: mutation testing

```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)"
```

- A clone for each point and a switch to its commit. `checkout` - only in the clones: in the working copy it would
  change the branch.

## 3. Without a human: at night or on weekends

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Commits to the working branch after a full run. Push - always the human.
- In the daytime, when the human is around, better not to give these two: a commit is a checkpoint.

## 4. Deny

```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)",
  "Read(**/playwright/.auth/**)"
]
```

- Push, rollback and deletion - only the human.
- `.env` - logins and passwords of the environment; `playwright/.auth/` - the saved login session. AI does not read
  them.
- The `.env.*` deny also covers `.env.example`: AI writes new variables into the main file (`MAIN`), the human moves
  them into the example.

## What not to give

- `Bash(npx *)`, `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` as a whole - that is any program or any
  request to the outside. Allow one command at a time, as above.
- Write access to the tracker and the wiki - only on the human's request.
- A run on the shared environment that writes data - only on the human's request.
