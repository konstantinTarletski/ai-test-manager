# 🔐 Permissions: so that it works without questions

Without permissions Claude Code asks about every command, and the step-by-step work stands still until a person
answers. Below - what to allow so that AI works on its own, and what to deny.

⚠️ Gathered from what was allowed on three projects; this set as a whole has not been tested yet.

Where: `.claude/settings.json` of the project (shared, in git) or `.claude/settings.local.json` (your own, not in
git). Permissions - in `permissions.allow`, denials - in `permissions.deny`; a denial is stronger than a permission.

## 1. The basics: AI writes tests, a person commits

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "allow": [
      "Bash(./gradlew *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(docker ps*)", "Bash(docker images*)"
    ]
  }
}
```

- `acceptEdits` - file edits without asking: tests, test data, test documents.
- `./gradlew *` - build, tests, coverage; the full build before a commit too.
- git - read only: history, diffs, the files of a commit.
- `docker ps`, `docker images` - check that Docker for the integration tests is alive.
- The repository is on a Windows disk and the work goes from WSL → the same for Windows git:
  `Bash(cmd.exe /c "git status*)` and so on.

## 2. Quality analysis: mutation testing

```json
"Bash(git clone --shared *)", "Bash(git -C * checkout *)",
"Bash(python3 -I */tools/mutation-check.py *)", "Bash(python3 -I */tools/testmetrics.py *)"
```

- A clone for each point and a switch to its commit. `checkout` - only in the clones: in the working copy it would
  change the branch.
- Analysis scripts: metrics from git and mutation testing.

## 3. Without a person: at night or on weekends

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Commits to the working branch after a full build - this is how the third project went. Push - always a person.
- In the daytime, when a person is around, better not to give these two: a commit is a checkpoint.

## 4. Deny

```json
"deny": [
  "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
  "Read(**/.env)", "Read(**/.env.*)"
]
```

- Push, rollback and deletion - only a person.
- `.env` - secrets, AI does not read them.

## What not to give

- `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` as a whole - that is any request to the outside or any
  program. Allow one script at a time, as in section 2.
- Write access to the tracker and the wiki - only when a person asks for it.
