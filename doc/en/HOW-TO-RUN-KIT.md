<!-- file version 2.2.0-dev.1 -->
# ⚙️ How to run the kit

English | [Русский](../ru/HOW-TO-RUN-KIT.md)

**AI writes the tests itself - by the rules, not "as it comes out".**

## What is in the kit

- **Rules** - what tests should be like; each kind has its own. How AI finds violations -
  [VIOLATIONS.md](VIOLATIONS.md).
- **Flow** - the order of work: steps, plans, documents; AI starts with it - [DESCRIBE_FLOW.md](DESCRIBE_FLOW.md).
- **Skills** - AI calls them itself during the work; some can also be run on their own.
- **Key parts of the system** - what to test first - [KEY-PARTS.md](KEY-PARTS.md).
- **Quality measurement** - 16 criteria: did the tests really get better - [QUALITY.md](QUALITY.md).

## 0. Quick start

In short, the whole start comes down to these commands. If you want to know what is behind them - read on for the
details.

```text
# into the folder with your repositories
cd ~/code
# download the kit
git clone https://github.com/konstantinTarletski/ai-test-manager.git

# into the kit folder
cd ~/code/ai-test-manager
# open Claude Code
claude
# install the kit into the project, the test kind - frontend (or backend, e2e, several separated by spaces, all - all)
/tests-install ~/code/my-project frontend

# into the project folder
cd ~/code/my-project
# open Claude Code
claude
# start the flow: AI asks its questions and begins to work
# (one kind - the flat layout, the path without the kind folder; several - docs/frontend/frontend-test-flow.md)
Write the frontend tests by docs/frontend-test-flow.md
# see how things are going - in the same session, at any moment: AI shows a report and goes on working
/tests-report
```

The layout in the project - [by folders or flat](PROJECT-STRUCTURE.md).

## 1. Install the kit

The kit is like a game installer: the kit repository is needed only for the install. A full copy stays in the
project, it does not refer to the kit repository.

Four ways, choose one.

**1. The skill `/tests-install`** - in Claude Code opened in the kit folder: the root of the kit repository, where you
cloned it (**example:** `~/code/ai-test-manager`). The skill is there, in `.claude/skills/tests-install/`
([kit structure](KIT-STRUCTURE.md)).

**Example:**
```text
cd ~/code/ai-test-manager
claude

/tests-install ~/code/my-project frontend
/tests-install ~/code/my-project backend e2e
/tests-install ~/code/my-project all
```

Windows: the path `C:\CODE\my-project` works too.

**2. From a session in the project** - Claude Code is opened in the project folder, one line.

**Example:**
```text
Install the test kit into this project: read ~/code/ai-test-manager/.claude/skills/tests-install/SKILL.md and do as it says, the kind is frontend.
```

It does the same as the skill.

**3. Just copy** - everything from `release/` ([what is in it](KIT-STRUCTURE.md)) into the documents folder of the
project, usually `docs/`, except the folders of the kinds you do not need (**example:** e2e is not needed - do not
copy the folder `e2e/`). The differences from the install:
- the skills are not connected - the flow then says to read their `SKILL.md`;
- the layout - only by kind folders;
- the main file is created by the first work.

**4. As a Claude Code plugin** - we do not clone the repository, Claude Code downloads the kit itself.

**Example:**
```text
# once: add the plugin source and install the plugin
claude plugin marketplace add konstantinTarletski/ai-test-manager
claude plugin install ai-test-kit@ai-test-kit

# go to the project folder
cd ~/code/my-project
claude
/ai-test-kit:tests-install ~/code/my-project frontend
```

- It installs the same into the project as way 1; only the name of the command is different.
- To update the plugin, then install the kit into the project once more:
  ```text
  claude plugin marketplace update ai-test-kit
  claude plugin update ai-test-kit@ai-test-kit
  ```

### What the install asks

First it shows what it will install: which files are new, which it will overwrite, which are already the same, the
file version in the project and in the kit. Then - the questions in one list, each with what it takes if you say
nothing.

**The project has no kit yet:**
- **Documents folder** - where to put the test documents. By default `docs`; the project already has `doc/` - it
  suggests that one.
- **Layout** - it shows trees: "Now", "Recommended", "Or":
  - [by folders](PROJECT-STRUCTURE.md#by-folders) - each kind in its own folder `docs/<kind>/`; recommended when you
    install several kinds;
  - [flat](PROJECT-STRUCTURE.md#flat) - everything right in `docs/`; recommended for one kind: the test documents
    are in the repository of that part (**example:** only the backend). It warns: `documents.md`, `terms.md` and the
    quality criteria are common, the other kinds take them too, if they are installed later.

**The kit is already installed - we update it or add a kind.** The same install skill once more: with the same
kinds - update, with a new one - add. The kit files are replaced by the new ones; where the kit is newer is seen from
the file version: "in the project 2.0 → installing 2.1.0".
- **The documents folder** is not asked - it is taken from the project's `documents.md`.
- **The layout** is asked only if you add a new kind to a flat one: it suggests laying things out by folders. You
  agree - it moves the documents itself and fixes the links inside the documents folder; the links from outside it
  names, we fix them after. In all other cases - no question: the layout stays as it is.
- **Old skill folders** that the kit has no more - it asks whether to delete them. The links to such skills it
  removes itself.
- **The main file** of a kind is not as in the sample - it brings it to the sample, without a question; it does not
  start a new work.
- **Plans and issues lists** are not touched.
- **The kit files in the project** are not edited by hand: to fix something - in the kit, then install again. Except
  the scripts in `docs/tools/`: AI fits them to the project itself, what it fixed - in the main file. An update
  overwrites them - move the fix into the kit first.

**In both cases:**
- **The project's own file with the same name as a kit file** - it does not overwrite it, it asks.
- **Your own skill folder with the name of a kit skill** - it does not touch it, it asks.

At the end - what was installed and where, the file version "before → after" and where to start. What it puts
where - [PROJECT-STRUCTURE.md](PROJECT-STRUCTURE.md).

### Documents folder: where the value comes from

The first one found:
1. in the install command (**example:** `/tests-install ~/code/my-project backend docs=doc`); a nested one is
   fine too - `docs=code-writing/tests`;
2. in the project's `documents.md` - if the kit is already installed there: the install finds the folder itself;
3. by default - `docs`.

The coverage norms are not install settings but the goals of a work: the work asks for them
("3. Questions before the start").

### After the install

The links `.claude/skills/tests-*` are not needed in the project's git - hide them (**example:** the line
`.claude/skills/tests-*` in `.git/info/exclude`).

## 2. Start

A new Claude Code session in the project folder, one line. The paths - for the layout
[by folders](PROJECT-STRUCTURE.md#by-folders):

| Tests | What to write |
|---|---|
| backend | "Write the backend tests by docs/backend/backend-test-flow.md" |
| frontend | "Write the frontend tests by docs/frontend/frontend-test-flow.md" |
| e2e | "Write the e2e tests by docs/e2e/e2e-test-flow.md" |

[The flat layout](PROJECT-STRUCTURE.md#flat) - without the kind folder: `docs/backend-test-flow.md`.

Or `/tests-work <kind>` - it starts a work, asks for the goals and at the end: "Shall I start the flow now?".

## 3. Questions before the start

In one list, each with the recommended option. "As you suggest" - it takes that one.

- **Goals of the work** - the coverage norms: unit tests overall, business logic, [key parts](KEY-PARTS.md); the size
  of a plan - 3-4 hours of AI work. By default - the norms of the rules (**example:** backend - 60 / 80 / 80%). You
  can raise them; you can answer "decide after the analysis" - by its numbers.
- **May the code be changed if a test finds a bug.** By default - **not at all**: the test pins how it is now, the bug
  goes to the issues list. You allowed it - it is written into the main file: who, when, what may change.
- **Long runs** - the check whether the tests catch errors: we put errors into a copy of the code one at a time and
  run the tests ([QUALITY.md](QUALITY.md)). It can take hours. Do it without you or wait for "yes".
- **New packages for the tests** - if they are needed (**example:** JaCoCo, Testcontainers): install without a
  question or ask.
- **Tools** - what the machine lacks for the build and the tests (**example:** JDK, Node, Docker, Playwright): AI names
  it in one list before the analysis. You install it, or AI after your "yes".
- **Claude Code permissions** - without them Claude Code asks about every command.
  - At every start AI checks by itself whether everything is allowed. It takes about 10 minutes.
  - Something is missing - it shows a ready block, you add it to `.claude/settings.local.json`.
  - The check is needed in auto mode too: if the company wants a question about a command (**example:** `curl`),
    Claude Code asks there as well.
- **Only e2e:**
  - **environment** - an own one is always needed; a shared one - you decide;
  - **test data** - is there enough of it for the main paths; not enough - it asks.
- **There is no test repository** - you create it, AI does not create repositories.

After the analysis - two more:
- **The goals - do we agree?** By the numbers of the analysis: is each item reachable and how many hours it takes. Lower
  a goal - only with your permission.
- **Rule differences for the project** - AI suggests what to remove or change in the rules for this project
  (**example:** there is no login - access rights tests are not needed). You decide together.

**You leave for the night** - say so at once. Then AI asks all its questions before the analysis and works on its own
after that. Wait until it says that everything is checked and you can go.

While you are away, a command that nobody has allowed may be needed. Then AI:
- does the same in another way - if the result is no worse;
- there is no other way - leaves it until you are back and does the rest;
- in the morning shows such commands first in the report.

## 4. What AI does

What AI does next and which documents it keeps - [DESCRIBE_FLOW.md](DESCRIBE_FLOW.md).

### See how things are going

In the same session, at any moment - it does not interrupt the work:
```text
/tests-report
```

It shows:
- how many % are done and at what time AI will finish;
- hours and tests by steps;
- the coverage: at the start and now;
- the problems found;
- what AI is waiting for from you.

## 5. A new work

`/tests-work <kind>` in the project - a new work with its own goals. When it is needed:
- the first time you agreed on less coverage, now you want more;
- you decided to drop the old work and start a new one.

**Example:**
```text
cd ~/code/my-project
claude
/tests-work backend
```

- Its own work folder, its own section in the main file; past works are not erased.
- The last work of this kind is done → its folder is already renamed to `-success`, the new one starts without
  questions.
- The last work of this kind is not finished → it warns: that work becomes invalid (the folder gets `-invalid`, the
  main file gets a note and the measurement of that day). Without "yes" it changes nothing.
- Works of different kinds do not get in each other's way: a new backend work does not interrupt the frontend one.
- The kind is not given: one kind is installed - it takes that one, several - it asks.
- At the end it asks: "Shall I start the flow now?".
