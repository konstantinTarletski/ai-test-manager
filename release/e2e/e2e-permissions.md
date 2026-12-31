<!-- file version 2.2.0-dev.1 -->
# 🔐 Permissions for e2e and working without the human

Without permissions Claude Code asks about every command, and the step-by-step work stands still until the human
answers. Below - what to check at the start, how to work without the human and what to allow so that AI writes e2e
tests on its own.

⚠️ Being gathered while working on the first project; this set as a whole has not been tested yet.

## 1. Check at the start: AI does it itself

At every start - a new work or going on with one - before the analysis, without being asked. In auto mode - too ("5").

The words for the human below are a sample: speak simply, without terms, in the human's language.

**Before the check - tell the human:**

> I'll check and prepare everything now, it takes about 10 minutes. Please stay around: if I need something, I'll ask
> about everything at once.

"About 10 minutes" is approximate. It will clearly take longer (**example:** the first build, installing the
environment) -> give your own time.

**The check:**

1. Write down everything needed until the end of the work: commands, packages, clones, commits. The base - "3. What to
   allow".
2. Check what of this the company denies or asks about: compare with the settings of the project, your own
   (`~/.claude/settings.json`) and the company's (managed settings, **example:** `~/.claude/remote-settings.json`). Read
   only `permissions` in them: `deny`, `ask`, `allow`. The company's rule is stronger than a permission in the project.
3. Run once what is already there: installing the dependencies, starting the own environment, one test in the browser; a
   commit - `git commit --dry-run`.
4. Ask the human about everything at once, in one list - together with the questions from "2. The human leaves" ->
   "Before the human leaves":
   - what to allow - as a ready block with the project's paths; the human adds it, AI does not change its own
     permissions;
   - what Claude Code will ask about anyway - what to replace it with, or run it now.
5. The human added the permissions -> step 3 once more.

**After the check - tell the human.** Everything is ready:

> I've looked at everything and prepared it, there should be no more questions. You can go, I'll take it from here.
>
> If something is not allowed while you are away:
> - first I'll look for another way to do the same thing, no worse;
> - if I don't find one, I won't simplify tests or skip checks: I'll leave it until you are back and do the rest;
> - if I can't go on at all, I'll stop and write what I did and what I need from you.

Something is left that the work cannot do without:

> Please don't go yet, I can't manage without you. I need: 1) ... 2) ...

## 2. The human leaves

**Before the human leaves:**

- All questions and permissions - in one list, before the analysis; each with the recommended option. The Claude Code
  permissions - the first question. The goals of a new work - here too: "Agreed" - as "Initial"?
- What is not known without the analysis -> ask in advance as a permission "if it is needed" (**example:** new packages
  for the tests, long runs).
- One question - one permission, no questions with several ticks.
- Do everything that needs a confirmation: network and environment checks, clones, installing packages.

**Without the human:**

- Only commands that pass without a question: one at a time, without variables and chains (`$S`, `&&`, `&`, `$(...)`).
- Commands the company asks about (**example:** `curl`) - do not run, even if they are allowed in the project.
- No stops until the end of all steps, the report - at the end (flow, "5. Report to the human"). Stop only when the
  human asks for it directly or when nothing more can be done without the human's answers.
- A message of the human in the middle of the work -> answer it and go on.

**A command is needed that will be asked about, or a command was refused** - in order:

1. There is another way with the same result -> do it that way.
2. There is none -> **do not do it worse**: do not simplify the test, do not skip the check, do not put a tick. The plan
   row - "waits for the human: the command ... is needed", and the command itself - into "Questions" under the plan
   table: the report (`/tests-report`) takes it from there. What depends on it waits too. The rest - do.
3. Nothing more can be done -> stop and write the report.

## 3. What to allow

Where: `.claude/settings.json` of the project (shared, in git) or `.claude/settings.local.json` (your own, not in
git) - before the work starts. Permissions - in `permissions.allow`, denials - in `permissions.deny`; a denial is
stronger than a permission.

```json
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "additionalDirectories": ["<part repository>", "<clones folder>"],
    "allow": [
      "Bash(npm ci)", "Bash(npm test*)", "Bash(npm run *)", "Bash(npx playwright *)",
      "Bash(git status*)", "Bash(git log *)", "Bash(git diff *)", "Bash(git show *)", "Bash(git branch *)",
      "Bash(git ls-files *)", "Bash(git ls-tree *)", "Bash(git cat-file *)", "Bash(git rev-parse *)",
      "Bash(git grep *)", "Bash(git blame *)",
      "Bash(git -C * status*)", "Bash(git -C * log *)", "Bash(git -C * diff *)", "Bash(git -C * show *)",
      "Bash(git clone --shared *)", "Bash(git -C * checkout *)",
      "Bash(ls *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)", "Bash(sed -n *)", "Bash(test -f *)",
      "Bash(cat *)", "Bash(cut *)", "Bash(sort *)", "Bash(uniq *)", "Bash(tr *)", "Bash(date*)",
      "Bash(docker ps*)", "Bash(docker images*)", "Bash(docker logs *)", "Bash(docker compose *)",
      "Bash(*/local-stand/up.sh*)", "Bash(*/local-stand/test.sh*)",
      "Bash(python3 -I */tools/test-docs.py *)",
      "Edit(/<part repository>/**)", "Write(/<part repository>/**)"
    ],
    "deny": [
      "Bash(git push*)", "Bash(git -C * push*)", "Bash(git reset --hard*)", "Bash(git clean*)", "Bash(rm -rf*)",
      "Read(**/playwright/.auth/**)",
      "Read(**/.env)", "Read(**/.env.*)"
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

**Mutation testing** - for the quality analysis and the check after every plan (flow, "3.4"):

- `git clone`, `checkout` - a clone for each point and a switch to its commit. `checkout` - only in the clones: in the
  working copy it would change the branch.
- The clones are outside the project (**example:** `~/.cache/<project>-tests`) -> their folder goes into
  `additionalDirectories`.

**Without the human, at night or on weekends - commits too:**

```json
"Bash(git add *)", "Bash(git commit *)"
```

- Commits to the working branch after a full run. Push - always the human.
- In the daytime, when the human is around, better not to give these two: a commit is a checkpoint.
- The repository is on a Windows disk and the work goes from WSL -> `Bash(cmd.exe /c "git add *)`,
  `Bash(cmd.exe /c "git commit *)`.

## 4. What to deny and what not to give

To deny - `deny` in the block above:

- Push, rollback and deletion - only the human.
- `.env` - logins and passwords of the environment; `playwright/.auth/` - the saved login session. AI does not read
  them.
- The `.env.*` deny also covers `.env.example`: AI writes new variables into the main file (`MAIN`), the human moves
  them into the example.

Not to give:

- `Bash(npx *)`, `Bash(curl *)`, `Bash(python3 *)`, `Bash(docker run *)` as a whole - that is any program or any
  request to the outside. Allow one command at a time, as above.
- Write access to the tracker and the wiki - only on the human's request.
- A run on the shared environment that writes data - only on the human's request.

## 5. Why Claude Code asks although it is allowed

- The order of the rules: `deny` -> `ask` -> `allow`. A command in `ask` is always a question, even if it is in `allow`;
  in auto mode - too.
- `ask` from the company settings cannot be cancelled in your own file. **Example:** `curl *`, `wget *`,
  `npm install *`, `pip install *`.
- A long command is checked part by part: one `curl` at the end - a question about the whole command.
- A program called through a variable (**example:** `$S/run.sh`) -> it cannot be checked in advance, there may be a
  question. Write the full path.
