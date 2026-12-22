<!-- file version 2.0-dev.11 -->
# 🔐 Permissions: so that it works without questions

Without permissions Claude Code asks about every command, and the step-by-step work stands still until the human
answers. Below - what to allow so that AI works on its own, and what to deny.

⚠️ Gathered from what was allowed on three projects; this set as a whole has not been tested yet.

Where: `.claude/settings.json` of the project (shared, in git) or `.claude/settings.local.json` (your own, not in
git). Permissions - in `permissions.allow`, denials - in `permissions.deny`; a denial is stronger than a permission.

## 1. Basic: AI writes tests, a human commits

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "additionalDirectories": ["<part repository>"],
    "allow": [
      "Bash(./gradlew *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(docker ps*)", "Bash(docker images*)",
      "Bash(python3 -I */tools/test-docs.py *)",
      "Edit(/<part repository>/**)", "Write(/<part repository>/**)"
    ]
  }
}
```

- `acceptEdits` - file edits without asking: tests, test data, test documents.
- `./gradlew *` - build, tests, coverage; the full build before a commit too.
- git - read only: history, diffs, the files of a commit.
- `docker ps`, `docker images` - check that Docker for the integration tests is alive.
- `test-docs.py` - test documents: names, renames, the "Total" of a plan.
- The repository is on a Windows disk and the work goes from WSL -> the same for Windows git:
  `Bash(cmd.exe /c "git status*)` and so on.
- `additionalDirectories`, `Edit`, `Write` - the part repository is outside the folder the session runs in (for
  example, linked into `project-repos/`): without them every edit there asks. The path is absolute, both: through the
  link and the real one (`readlink -f`).

## 2. Quality analysis: mutation testing

```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)",
"Bash(python3 -I */tools/mutation-check.py *)", "Bash(python3 -I */tools/testmetrics.py *)"
```

- A clone for each point and a switch to its commit. `checkout` - only in the clones: in the working copy it would
  change the branch.
- Analysis scripts: metrics from git and mutation testing.

## 3. Without a human: at night or on weekends

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Commits to the working branch after a full build - this is how the third project went. Push - always the human.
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

- `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` as a whole - that is any request to the outside or any
  program. Allow one script at a time, as in section 2.
- Write access to the tracker and the wiki - only on the human's request.
