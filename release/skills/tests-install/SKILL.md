---
name: tests-install
description: Install the test kit into a project or update it there - the kit files into the project's documents folder, the scripts into tools/, the gaps (document folders, coverage norms) with the project's values, not given by the human - the defaults. Use when asked to "install the test kit", "set up the test rules", "update the kit in the project". Called as /tests-install <project folder>.
---

# /tests-install - install or update the test kit

Parameter - the project folder: the root of the repository we install into; none - ask. The kit - three levels above
the real skill folder (`readlink -f`); the script - `python3 -I <kit>/tools/tests-install.py` (below -
`tests-install.py`). The gaps, their defaults and what they mean - `tests-settings.md` next to the `skills/` folder; the
project has its own copy, `SETTINGS` in `documents.md`.

## Steps

1. **What is there:** `tests-install.py <project>` - without `--write` it only shows the values, new files, files it
   would overwrite, and the same ones.
2. **Questions - in one list**, each with the value we take if the human says nothing:
   - **first install** (`settings  new` in the output) - all gaps from `tests-settings.md`; next to them - what the
     project already has (**example:** documents in `doc/`, not in `docs/`);
   - **update** - the values are already in the project's `SETTINGS`, we do not ask them; only gaps that are not there
     (`warning` in the output);
   - **would overwrite a file that is not in the kit** (the project's own file with the same name) - ask, do not
     overwrite;
   - **own skill folder** in `.claude/skills/` with the name of a kit skill (`own folder` in the output) - ask; the
     script leaves it alone and sets no link.
3. **Install:** `tests-install.py <project> <key>=<value> ... --write` - only the keys the human named differently from
   the default or from the project's `SETTINGS`. The project's own file with the same name is not overwritten - first
   the human renames or moves it. The script connects the kit skills with links
   `.claude/skills/<skill>` -> `<docs>/skills/<skill>`: on Windows and on a Windows drive under WSL - a junction,
   otherwise - a symlink.
4. **Summary for the human:** what was installed and where, which values are not the defaults, what was overwritten,
   which skills are connected. The commit - the human.

To change a value later - in the project's `SETTINGS`, then `/tests-install` again; the gaps are not edited in other
kit files.
