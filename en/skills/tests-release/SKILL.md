---
name: tests-release
description: Release of the ai-test-manager repository - build the English version en/ from the source ru/, check it and prepare the commit and the tag; copies of the rules into projects - only when told. Use when asked to "release ai-test-manager", "build the English version", "release a version". Invoked as /tests-release <version>, for example /tests-release v1.0.
---

# /tests-release - release of ai-test-manager

The parameter - the version number (`v1.0`, `v1.1`); none - ask. The source text - `ru/`, the English one - `en/`: the
file names and the tree are the same. The repository root is three levels above the real skill folder (`readlink -f`).

1. **What changed.** The last tag - `git describe --tags --abbrev=0`; the files of `ru/` changed since it -
   `git diff --name-status <tag> -- ru/` and the ones not committed yet (`git status --short ru/`). No tags → the whole
   `ru/`. Show the list and wait for "yes".
2. **Translation.** Translate each changed file from `ru/<path>` into `en/<path>` one to one: the same sections, table
   rows, items, order, links, code blocks; do not shorten or retell. The `en/` style: plain words, ASCII punctuation
   (`-` instead of dashes, straight quotes), no extra emoji where `ru/` has none. A file deleted in `ru/` → delete it in
   `en/` only after "yes".
3. **Root READMEs.** `README.ru.md` changed → `README.md` from it, the same way.
4. **Check:**
   - every file of `ru/` has a pair in `en/`, no extra files in `en/`;
   - links in `en/` lead to existing files;
   - no Cyrillic in `en/` (`grep -rlP '\p{Cyrillic}' en/`).
5. **Summary for the person:** the list of files to commit and the commit message
   `release <version>: <what changed, briefly>`. The commit, the tag `<version>` and the push are done by the person.
6. **Projects.** The rules that are copied into projects changed (`backend/terms.md`, `key-parts-flow.md`,
   `backend-test-flow.md`, `backend-test-rules.md`, `documents.md`) → say in which projects the old copies are, and
   copy from `en/` only after "yes".
