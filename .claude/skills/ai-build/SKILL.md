---
name: ai-build
description: Building the AI Test Kit repository - compile builds the Russian Jinja2 templates from src/ into the Russian build/, release translates the changed files of build/ into English in release/ by hashes. Use when asked to "build", "compile", "release", "release a version", "translate what changed". Invoked as /ai-build compile, /ai-build release <version>, /ai-build release code <version> or /ai-build release doc: release - the kit and the documents, release code - only the kit, release doc - only the documents; for example /ai-build release 2.1.1, /ai-build release 2.1.1-dev, /ai-build release code 2.1.1, /ai-build release doc.
---
<!-- file version 2.2.0-dev.1 -->

# /ai-build - building AI Test Kit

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
- `release/` - the English clean copy, laid out as a project's `<docs>`: the kit files (without `BUILD` and `FROM`
  marks, with `SET` marks); the common files, `skills/` and `tools/` (all scripts) at the top, the files `<kind>-*.md`
  in `release/<kind>/`. Each file - once. What goes where - `[release]` in `vars.toml`.
  `build/hashes.json` - from which text of `build/` (without marks) each file was translated.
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

Release - only the English clean copy. It does not copy into projects ("To projects").

| Command | What it releases |
|---|---|
| `/ai-build release <version>` | `release code <version>`, then `release doc` - nothing more |
| `/ai-build release code <version>` | only the kit: `build/` -> `release/`, the kit's skills -> `.claude/skills/` |
| `/ai-build release doc` | only the documents: `doc/ru/` -> `doc/en/`, `README.ru.md` -> `README.md`, the number - of the last release |

Only on the human's word. The human names the version, always three numbers: a release - `2.1.1`, a build on the way to
it - `2.1.1-dev`. Not named - ask and wait.

1. **Version** (except for `release doc`) - `python3 -I tools/ai-build.py version <version>`: `WARNING` - not in order
   after the last release -> show it to the human and wait for "yes". Then `compile` (above).
2. `python3 -I tools/ai-build.py changed` - what to translate, in pairs "Russian -> English"; `changed code` - only the
   kit, `changed doc` - only the documents. The kit: `build/` -> `release/` (a file of a kind - into `release/<kind>/`)
   or `.claude/skills/`; the documents: `doc/ru/` -> `doc/en/`, `README.ru.md` -> `README.md`; `new`,
   `changed`, `removed`, `no source` - an English document in `doc/en/` without a Russian one. Show the list and
   translate, do not wait for "yes".
3. **Translation.** Every `new` and `changed` Russian file -> its English file, one to one: the same sections, items,
   table rows, order, code blocks; change nothing, do not shorten and do not retell. A `build/` file - without marks:
   `python3 -I tools/ai-build.py strip build/<path>`; the `SET` marks stay in it - carry them over as they are, do not
   translate the key and the value. Style: plain words, ASCII punctuation (`-` instead of dashes,
   straight quotes). Labels that `tools/test-docs.py` reads (plan columns, issue fields, "Open") - exactly the
   English ones from the top of the script. Links to `doc/ru/` -> to `doc/en/`, to a `build/` file -> to its English
   file in `release/`, to `README.ru.md` -> to `README.md`. The top of a document - the number
   (`<!-- file version ... -->`) and the language line under the title (the links "English" and "Russian") - is not
   translated: `mark` puts them.
4. After each translated file - `python3 -I tools/ai-build.py mark <Russian file>` (path from the root): it remembers
   the translation, and puts into a document and its translation the number from `VERSION` and, under the title, links
   to each other. The kit - at the end `python3 -I tools/ai-build.py pack`: the scripts of `tools/` into
   `release/tools/`. The copies are not edited by hand.
5. `removed` -> delete the English file only after "yes", then `python3 -I tools/ai-build.py mark <Russian file>` -
   the script forgets it. `no source` -> delete the English document only after "yes" or write its Russian source.
6. **Check:** `changed` (with the same `code` or `doc`) is empty, no `copy`, `ru link`, `en link` and `no lang` lines in
   it: in the English files every link leads to an English one, in the Russian documents - to a Russian one (`doc/ru/`,
   `build/`); except the link of a document to its own translation and the links to a whole
   folder (**example:** `build/`). The kit -
   `python3 -I tools/ai-build.py gaps`: the `SET` marks in the English files are the same as in `build/`. No `BUILD` or
   `FROM` marks and no Cyrillic in the English files, except the language line
   (`grep -rnP --include='*.md' '\p{Cyrillic}|<!-- (BUILD|/?FROM)' release/ .claude/skills/ doc/en/ README.md | grep -v ':English | '`);
   links lead to existing files.
7. **Number** - the last step of a kit release (`release`, `release code`; in `release doc` the number is put by `mark`):
   `python3 -I tools/ai-build.py stamp <version>`; not in order, but the human said "yes" - with `--anyway`. To a build
   `2.1.1-dev` the script itself gives the next number: `2.1.1-dev.<N>`. Something is not translated - the script does
   not put the number. Before the real release the documents are translated too (`changed doc` is empty). The number
   goes into all files at once: `release/`, the kit's skills in `.claude/skills/`, the scripts `tools/`, the documents
   `doc/ru/` and `doc/en/`, both README; also into `VERSION` in the root of the repository and into
   `.claude-plugin/plugin.json`. The form: `<!-- file version 2.1.0 -->` on top (a skill - after its front matter), a
   script - `# file version 2.1.0` under the first line; the word "kit" is not in the project's files. There is no
   number in `src/` and `build/`: the next release is built from them.
8. **Summary for the human:** the files for the commit and the commit message: `release <number>: <what changed,
   briefly>`, for `release doc` - `docs: <what was translated>`. The human does the commit and push. A tag - only for
   the real release: `v<version>` on its commit in the main branch, set by the human (**example:** `v2.1.0`).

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
- It is not silent: something is not read, not found, not counted - `WARNING <what>` in stderr; it cannot go on -
  `ERROR <what>` and an exit code that is not 0. AI sees it and fixes it (flow, "0. Documents").
- After a change - Ruff: `ruff check tools && ruff format tools`, the settings - `ruff.toml`.

## To projects

Only on the human's word, separately from release - with the `tests-install` skill
(`.claude/skills/tests-install/SKILL.md`): it puts the common part of `release/` and the folders of the needed kinds
into the project, the project's values into the gaps. The kit in a project is a full copy, without links to AI Test
Kit: the project does not need this repository.
