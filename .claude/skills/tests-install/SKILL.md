---
name: tests-install
description: Install the test kit into a project or update it there - the kit files into the project's documents folder, the scripts into tools/, the gaps (document folders, coverage norms) with the project's values, not given by the human - the defaults. Installs the test kinds separately or together: backend, frontend, e2e, all. Use when asked to "install the test kit", "set up the test rules", "update the kit in the project". Called as /tests-install <project folder> <kind>... | all, for example /tests-install C:\CODE\my-project frontend.
---

# /tests-install - install or update the test kit

Parameters - the project folder (the root of the repository we install into) and the test kinds: `backend`,
`frontend`, `e2e`, several separated by spaces or `all`; what is missing - ask. The kit - three levels above the real
skill folder (`readlink -f`); what is installed - `release/<kind>/` of the kit as a whole into the project's
documents folder, the scripts - into its `tools/`. The script - `python3 -I <kit>/tools/tests-install.py` (below -
`tests-install.py`). The gaps, their defaults and what they mean - `tests-settings.md` in `release/<kind>/` of the
kit; the project has its own copy, `SETTINGS` in `documents.md`.

## Steps

1. **What is there:** `tests-install.py <project> <kinds>` - without `--write` it only shows the values, new files,
   files it would overwrite, and the same ones.
2. **Questions - in one list**, each with the value we take if the human says nothing:
   - **first install** (`settings  new` in the output) - the gaps of the kinds chosen: the script shows only them; next to them - what the
     project already has (**example:** documents in `doc/`, not in `docs/`);
   - **update** - the values are already in the project's `SETTINGS`, we do not ask them; only gaps that are not there
     (`warning` in the output);
   - **would overwrite a file that is not in the kit** (the project's own file with the same name) - ask, do not
     overwrite;
   - **own skill folder** in `.claude/skills/` with the name of a kit skill (`own folder` in the output) - ask; the
     script leaves it alone and sets no link;
   - **old place** (`old place` in the output) - kit scripts of an earlier install outside `<docs>/tools/`: ask whether
     they can be deleted.
3. **Install:** `tests-install.py <project> <kinds> <key>=<value> ... --write` - only the keys the human named differently from
   the default or from the project's `SETTINGS`. The project's own file with the same name is not overwritten - first
   the human renames or moves it. The script connects the kit skills with links
   `.claude/skills/<skill>` -> `<docs>/skills/<skill>`: on Windows and on a Windows drive under WSL - a junction,
   otherwise - a symlink.
4. **Old place** - the human allowed it: delete these files and fix the links to them in the project's documents
   (**example:** `tools/test-docs.py` -> `docs/tools/test-docs.py`); the project's own files in `tools/` stay.
5. **Summary for the human:** the release number - in the project before and now (`release` in the output); what was
   installed and where, which values are not the defaults, what was overwritten,
   which skills are connected. The commit - the human.

To change a value later - in the project's `SETTINGS`, then `/tests-install` again with the same kinds; the gaps are
not edited in other kit files.
