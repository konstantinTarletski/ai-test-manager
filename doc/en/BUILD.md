<!-- file version 2.2.0-dev.1 -->
# 🏗️ Your own version of the kit: how it is built

English | [Русский](../ru/BUILD.md)

For those who change the kit to suit themselves. Not required: the finished kit is enough. Your own version - if you need
your own rules, your own order of work or your own test kind. To install the finished kit -
[HOW-TO-RUN-KIT.md](HOW-TO-RUN-KIT.md).

## In short

1. **You edit `src/`** - the rules, the flow, the quality method, the skills.
2. **You build** - `/ai-build compile` → `build/`. You read `build/`: only what was needed has changed.
3. **You release** - `/ai-build release 2.1.1`: the kit in English into `release/` and the documents.
4. **You try it** on an empty project - `/tests-install ~/code/XXX backend`.

The whole way - from the sources to a project:

```text
 src/                     build/                  release/                 project
 Russian templates ─────► Russian text  ────────► English text     ──────► <docs>/
 we edit only here        we read and check       like <docs> of a project put there by the install skill
          compile                    release                   /tests-install
```

Where which folders of the kit repository are - [KIT-STRUCTURE.md](KIT-STRUCTURE.md).

## How to make your own - step by step

All commands - in Claude Code opened in the kit folder.

### Fix a rule

1. **Find the place** - in `build/`: the finished Russian text is there, that is what we read.
2. **Where it comes from** - by the marks in the file, HTML comments:
   - at the top - `BUILD from src/_test-flow.md.j2 + src/backend-test-flow.md.j2; ...`: which templates the file is
     built from; text without marks - from the first one, the common one;
   - `FROM src/backend-test-flow.md.j2, block coverage` - a piece from the template of the kind, its block `coverage`;
   - `FROM vars.toml: docs.PLAN` - a value from `src/vars.toml`: it is edited there, in all files at once.
3. **Fix it** - in `src/`, not in `build/`: the next build overwrites `build/`.
4. **Build and compare:**
   ```text
   /ai-build compile
   git diff --stat build/
   ```
   Only the needed files and lines have changed - the fix is right. Something else has changed - the fix touched a common
   piece.

**Example:** the backend has another coverage norm - not the text of the rules but `[kinds.backend.norm]` in
`src/vars.toml`: it gets into the rules, into the goals of a work and into the examples of the skills by itself.

### Add a test kind

**Example** - the kind `mobile`:
1. **Files in `src/`** - by the sample of any kind:
   - `mobile-test-flow.md.j2` - starts with `{% extends "_test-flow.md.j2" %}`, then only its own blocks;
   - `mobile-test-quality-method.md.j2` - the same way, from `_test-quality.md.j2`;
   - `mobile-permissions.md.j2` - the same way, from `_permissions.md.j2`;
   - `mobile-test-rules.md` - its own rules, without a common template; `.j2` - only if there is something to fill in.
2. **A section in `src/vars.toml`:**
   ```toml
   [kinds.mobile]
   title = "Mobile tests"
   tools = []            # the kind's own scripts, if there are any

   [kinds.mobile.norm]   # coverage norms - the kind's own, by the section "1. Coverage" of its rules
   unit = 60
   business = 80
   key_parts = 80
   ```
3. **Build** - `/ai-build compile`. A block the kind must fill in (`required`) is left empty → the build stops and names
   it. The common flow has 11 such blocks. A value that a template takes from `vars.toml` is missing - it also stops and
   names it.
4. **Skills** - the descriptions of the skills list the kinds (`<backend|e2e|frontend>`): add the new one.
5. **Check** - by a trial install (below, "Check before a release").

### Add a script

1. **Put it into `tools/`** - how to write it, below, "Kit scripts".
2. **Write it into `src/vars.toml`:**
   - all kinds need it - into `tools` of the section `[release]`;
   - only one - into `tools` of the section `[kinds.<kind>]`.
3. **Copy it into the release** - `python3 -I tools/ai-build.py pack`: the script goes into `release/tools/`.
4. **Say where to call it** - in the flow or the quality method of the kind: what the script does and with which
   parameters.

### Check before a release

```text
/ai-build compile
git diff --stat build/
mkdir /tmp/try-project
python3 -I tools/tests-install.py /tmp/try-project backend --from=build
/ai-build release 2.1.1
```

- `git diff --stat build/` - only what was needed has changed.
- A trial install into an empty folder: `--from=build` takes the Russian `build/`, without `--write` it only shows what it
  would install; with `--write` it installs, you can open and read it.
- `/ai-build release 2.1.1` translates what has changed, checks the gaps and puts the number: `changed`, `mark`, `pack`,
  `gaps`, `stamp` - below, "Release".
- Then - a real project: `/tests-install ~/code/my-project backend`, and a session in it - "Write the tests by ...".

## The common part and the "implementations"

Much is the same for all test kinds: the steps of the work, the order, the documents.
- The common part - in one file.
- Each test kind - Java, frontend, e2e - has only its differences.

As in Java: the common file is an abstract class with empty places, the file of a kind is a subclass that fills them in.

```text
 common, one for all       differences of a kind             compiled

                      ┌──► + backend-test-flow.md.j2   ──►  build/backend-test-flow.md    Java
 _test-flow.md.j2  ───┼──► + frontend-test-flow.md.j2  ──►  build/frontend-test-flow.md   frontend
                      └──► + e2e-test-flow.md.j2       ──►  build/e2e-test-flow.md        e2e
```

Three families of files are built this way:

| Common file | What is in it | Files of the kinds |
|---|---|---|
| `_test-flow.md.j2` | flow: steps, order of work, documents | `<kind>-test-flow.md.j2` |
| `_test-quality.md.j2` | the method of analyzing test quality: 16 criteria, the measurement | `<kind>-test-quality-method.md.j2` |
| `_permissions.md.j2` | Claude Code permissions and working without the human | `<kind>-permissions.md.j2` |

The test rules (`<kind>-test-rules.md`) are each kind's own, without a common file.

The rest - one file for all kinds:
- `documents.md` - where each document is, and the documents folders of the project;
- `terms.md` - terms;
- `test-quality-criteria.md` - 16 quality criteria in plain words;
- `skills/` - Claude Code skills.

The templates are Jinja2:
- `{% block %}` - an empty place that a kind fills in;
- `{{ name }}` - a value from `src/vars.toml`: coverage norms, document paths. One value in one place, and it gets into
  the text everywhere it is needed;
- `.j2` - only for a file that has something to fill in or blocks; the rest are plain `.md` (**example:**
  `e2e-test-rules.md`).

**Example:**
```text
_test-flow.md.j2:              Which errors - these by default ...:
                               {% block step_last_what %}{% endblock %}

frontend-test-flow.md.j2:      {% block step_last_what %}
                                 - mutants - about 2 per critical file ...
                               {% endblock %}

compiled -
build/frontend-test-flow.md:   Which errors - these by default ...:
                                 - mutants - about 2 per critical file ...   ◄── from frontend-test-flow.md.j2
```

## Build: src → build

The skill `/ai-build compile`. Inside it runs:

```text
python3 -I tools/ai-build.py compile
```

- It compiles all templates of `src/` into `build/` - the finished Russian text.
- `build/` has `FROM` marks: where each piece was taken from. The human says what to fix by `build/` → we fix the place
  from the mark in `src/` → `compile` again.
- We do not edit `build/` by hand: the next build overwrites it.
- What goes into which kind at a release - the list `[release]` in `src/vars.toml`.

In `build/` all files are in one folder, without kind folders, each one - once:

```text
 build/
 ├── backend-test-flow.md            ┐
 ├── backend-test-rules.md           │
 ├── backend-test-quality-method.md  │  files of the kinds: each kind has its own
 ├── backend-permissions.md          │
 ├── frontend-..., e2e-...           ┘
 ├── documents.md                    ┐
 ├── terms.md                        │  common - one for all kinds
 ├── test-quality-criteria.md        ┘
 ├── skills/                         skills - also one each: both for projects and the kit's own
 └── hashes.json                     which text each English file was translated from (`release/`, `doc/en/`)
```

In `release/` the files of the kinds go into the kind folders, the rest - at the top.

## Release: build → release

A skill, three commands:
- `/ai-build release 2.1.1` - everything: `release code 2.1.1`, then `release doc`;
- `/ai-build release code 2.1.1` - only the kit;
- `/ai-build release doc` - only the documents: `doc/ru/` → `doc/en/`, `README.ru.md` → `README.md`; under the title of
  each one - a link to its translation.

Inside it runs the commands below.

`release/` is the English translation of `build/`:
- without marks, one to one;
- laid out the way it goes into `<docs>` of a project: the common files at the top, the files of a kind - in the kind
  folder;
- each file - once.

```text
 release/
 ├── documents.md, terms.md, test-quality-criteria.md
 ├── skills/tests-*
 ├── tools/        all scripts: test-docs.py, mutation-check.py, testmetrics.py, frontend-coverage.py,
 │                 frontend-testmetrics.py
 ├── backend/      backend-*.md
 ├── frontend/     frontend-*.md
 └── e2e/          e2e-*.md

 .claude/skills/   the kit's own skills in English: ai-build, tests-install - not in release/
 VERSION           in the root of the repository: the release number, the same as in every file
 build/hashes.json which text of build/ each file was translated from
```

- The build script copies the scripts from `tools/` into `release/tools/`. The copies are not edited by hand.
- Which files to translate the script knows itself: `build/hashes.json` remembers which text of `build/` each English file
  was translated from.

```text
python3 -I tools/ai-build.py version 2.1.1  ← is the number in order?
python3 -I tools/ai-build.py changed [code|doc]  ← what has changed and waits for translation: kit, documents or all
python3 -I tools/ai-build.py mark <source>       ← translated → remember it; for documents - the number and links to each other
python3 -I tools/ai-build.py pack           ← the scripts - into release/tools/
python3 -I tools/ai-build.py gaps           ← the gaps in the English text are the same as in the Russian one
python3 -I tools/ai-build.py stamp 2.1.1    ← the number into all files
```


## Release number

- The number is the same in all files: `release/`, the kit's skills, the scripts `tools/`, the documents `doc/`, both
  README:
  - at the top - `<!-- file version 2.1.0 -->`, "file version"; it is not seen on a GitHub page, only in the file itself;
  - in scripts - `# file version 2.1.0`;
  - the word "kit" is not in the project's files;
  - the same number - in `VERSION` in the root of the repository and in `.claude-plugin/plugin.json`;
  - there is no number in `src/` and `build/`: the next release is built from them.
- The human names the number, always three numbers.
- In order - the next one after the last release: after `2.1.0` it is `2.1.1`, `2.2.0` or `3.0.0`. Another one - the
  script warns.
- An intermediate build - `2.1.1-dev`: the script itself puts `2.1.1-dev.<N>`, `N` grows by 1 with every build. The
  release is always newer than its builds.
- The tag `v2.1.1` on the release commit is set by the human.

## Gaps - the project's values

Some values are each project's own: the documents folder `<docs>` (the folders of the parts - `<docs>/<kind>/` or, in the
flat layout, `<docs>` itself). The coverage norms are not gaps but the goals of a work in the main file of the kind (the
skill `tests-work`).
- In the kit files such a value stands between the marks `<!-- SET: key -->value<!-- /SET -->`.
- At the install the script puts the project's value there.
- Which variables are gaps: `[gaps]` in `src/vars.toml`.
- Where they are in a project - `documents.md`: the script takes them from there at an update.

## The kit's own skills

`ai-build` and `tests-install`:
- the sources are in `src/skills/`, next to the skills for projects; the English text - in `.claude/skills/` of the kit
  repository, not in `release/`;
- they are for working with the kit, not for projects.

## Kit scripts

How to write a script in `tools/` that is installed into projects - the skill `/ai-build`, the section "Kit scripts". In
short:
- it works on any project;
- only the standard library of Python;
- everything that differs between projects - by a parameter or a settings file;
- it is not silent: something is not counted - `WARNING`, it cannot count - `ERROR`; AI sees it and fixes it;
- the check of the code - `ruff check tools && ruff format tools`.
