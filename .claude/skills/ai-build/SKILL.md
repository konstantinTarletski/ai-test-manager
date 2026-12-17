---
name: ai-build
description: Building the ai-test-manager repository - compile builds the Russian Jinja2 templates from src/ into the Russian build/, release translates the changed files of build/ into English in release/ by hashes. Use when asked to "build", "compile", "release", "release a version", "translate what changed". Invoked as /ai-build compile or /ai-build release [<version>], for example /ai-build release or /ai-build release 2.1.
---

# /ai-build - building ai-test-manager

The root of the repository - three levels above the real skill folder (`readlink -f`). The script -
`tools/ai-build.py`; what is where and how it is built - at its top.

- `src/` - sources: Russian templates `*.md.j2`, plain `*.md` and the variables `vars.toml`. We edit only here.
  A template - only if the file has variables or blocks; none - a plain `.md`, it is copied into `build/` as it is.
  A template with `_` at the start of the name is shared ("abstract class"), it is not compiled on its own: the
  templates of the kinds extend it.
- `build/` - the compiled Russian: people and AI read it, we do not edit it by hand. Source marks - where what came
  from, HTML comments `<!-- ... -->` (the exact form - at the top of `tools/ai-build.py`):
  - `BUILD` at the top - which templates the file is built from;
  - `FROM src/<file>, block <name>` and `/FROM <name>` around text - the text of a block of that file;
  - `FROM vars.toml: <name>` and `/FROM` around a value - a value from `vars.toml`;
  - text outside `FROM` marks - from the first template in `BUILD`.
  The human says what to fix by `build/` -> we fix the place from the mark in `src/` -> `compile` at once.
- **Gap** - `<!-- SET: <key> -->value<!-- /SET -->`: a value the `tests-install` skill sets in a project; which
  variables are gaps - `[gaps]` in `vars.toml`. The mark is not for reading but for the install: it is not mixed with
  `FROM`, in the release it stays. A gap inside code - the build fails.
- `release/` - the English clean copy by kind: `release/<kind>/` - all a project needs for the kind: the kit files
  (without `BUILD` and `FROM` marks, with `SET` marks) and `tools/` (the scripts). What goes where - `[release]` in
  `vars.toml`: the files `<kind>-*.md`, the common files and skills - in every kind, the scripts - the common ones and
  the kind's own. `release/hashes.json` - from which text of `build/`
  (without marks) each file was translated.
- `.claude/skills/` - the kit's own skills (`ai-build`, `tests-install`) in English: for the kit repository, not for
  projects.

## compile

1. `python3 -I tools/ai-build.py compile`. Failed (a variable is missing, a kind did not fill a required block) ->
   show the error and the place; do not work around it.
2. The script listed files of `build/` without a source -> show them; delete - only after "yes".
3. Check what was compiled: lines not longer than 120 characters (except the build comments), links lead to existing
   files and headings, no `{{`, `{%`, `{#` left in the text.
4. Summary for the human: what was compiled and what changed in `build/` (`git diff --stat -- build/`).

## release

Release - only the English clean copy: `release/`, `.claude/skills/`, `doc/en/`, `README.md`. It does not copy into
projects ("To projects").

Only on the human's word. Every release has a release number (step 7). A new version (`2.1`) - only if the human
named it: it goes into `[release]` of `vars.toml`, the number starts again from 1; not named - the same version, do
not ask.

1. `compile` (above).
2. `python3 -I tools/ai-build.py changed` - what to translate, in pairs "Russian -> English": `build/` ->
   `release/<kind>/` (a common file - into the first kind of `[kinds]`) or `.claude/skills/`, `doc/ru/` ->
   `doc/en/`, `README.ru.md` -> `README.md`; `new`, `changed`, `removed`. Show the list and wait for "yes".
3. **Translation.** Every `new` and `changed` Russian file -> its English file, one to one: the same sections, items,
   table rows, order, code blocks; change nothing, do not shorten and do not retell. A `build/` file - without marks:
   `python3 -I tools/ai-build.py strip build/<path>`; the `SET` marks stay in it - carry them over as they are, do not
   translate the key and the value. Style: plain words, ASCII punctuation (`-` instead of dashes,
   straight quotes). Labels that `tools/test-docs.py` reads (plan columns, issue fields, "Open") - exactly the
   English ones from the top of the script. Links to `doc/ru/` -> to `doc/en/`, to `build/` -> to `release/`, to
   `README.ru.md` -> to `README.md`; the link to the other language (`README.ru.md` <-> `README.md`, "Russian" written
   in Russian / "English") stays.
4. After each translated file - `python3 -I tools/ai-build.py mark <Russian file>` (path from the root): it also
   copies the English file into the other kinds. At the end - `python3 -I tools/ai-build.py pack`: the scripts of
   `tools/` into `release/<kind>/tools/` and all the copies. The copies are not edited by hand.
5. `removed` -> delete the English file only after "yes".
6. **Check:** `changed` is empty (no `copy` lines in it either); `python3 -I tools/ai-build.py gaps` - the `SET` marks in the English files are the
   same as in `build/`; no `BUILD` or `FROM` marks and no Cyrillic in `release/`, `.claude/skills/`, `doc/en/` and
   `README.md`, except the link "Russian" (written in Russian) to `README.ru.md`
   (`grep -rlP --include='*.md' '\p{Cyrillic}|<!-- (BUILD|/?FROM)' release/ .claude/skills/ doc/en/ README.md`); links lead to
   existing files.
7. **Release number** - the last step: `python3 -I tools/ai-build.py stamp`. It puts the next number
   `<version>.<N>` into all files of `release/` at once and into `release/VERSION`: `version` - from `[release]` in `vars.toml`, `N` - one more
   than the last one, a new `version` - again from 1. The number in a file: `<!-- kit 2.0.1 -->` on top (a skill -
   after its front matter), a script - `# kit 2.0.1` under the first line.
8. **Summary for the human:** the files for the commit and the commit message `release <number>: <what changed,
   briefly>`. The human does the commit and push; after the commit in the main branch - the tag
   `v<number from release/VERSION>` on that commit, also the human (**example:** `v2.0.1`).

## Kit scripts

How to write a script in `tools/` that is installed into projects:
- Python 3, only the standard library; run with `python3 -I`.
- It works on any project: nothing of a particular project in the code. What differs between projects - a parameter
  or a settings file of the project (**example:** `tools/frontend-coverage/<repo>.json`); by default - the most common
  case.
- The patterns of paths and names that differ between projects - at the top of the file.
- At the top of the file - what it does, how to run it, what it counts.
- It does not change the project's code; it changes it only in a clone (**example:** `mutation-check.py`).
- Before it goes into the kit - check it on two or three projects with a different layout.
- That is not possible - the script does not go into the kit: the method says what to count, AI counts it itself.

## To projects

Only on the human's word, separately from release - with the `tests-install` skill
(`.claude/skills/tests-install/SKILL.md`): it puts the needed kinds from `release/<kind>/` into the project and the
project's values into the gaps. The kit in a
project is a full copy, without links to ai-test-manager: the project does not need this repository.
