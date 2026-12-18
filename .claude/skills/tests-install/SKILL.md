---
name: tests-install
description: Install the test kit into a project or update it there - the kit files into the project's documents folder, the scripts into tools/, the gaps (document folders) with the project's values, not given by the human - the defaults; the main file of each kind - create it or bring it to its form, a new work with its own goals. Installs the test kinds separately or together: backend, frontend, e2e, all. Use when asked to "install the test kit", "set up the test rules", "update the kit in the project". Called as /tests-install <project folder> <kind>... | all, for example /tests-install C:\CODE\my-project frontend.
---

# /tests-install - install or update the test kit

Parameters - the project folder (the root of the repository we install into) and the test kinds: `backend`,
`frontend`, `e2e`, several separated by spaces or `all`; what is missing - ask. The kit - three levels above the real
skill folder (`readlink -f`); what is installed - `release/<kind>/` of the kit as a whole into the project's
documents folder, the scripts - into its `tools/`. The script - `python3 -I <kit>/tools/tests-install.py` (below -
`tests-install.py`).

The gaps - the document folders: `docs` and `docs.<kind>`. The defaults - in the kit's `documents.md`, the project's
values - in its `documents.md`. The coverage norms are not gaps: they are in the "Goals" of a work, in the main file
of the kind (step 4).

## Steps

1. **What is there:** `tests-install.py <project> <kinds>` - without `--write` it only shows the values, new files,
   files it would overwrite, and the same ones.
2. **Questions - in one list**, each with the value we take if the human says nothing:
   - **first install** (`settings  new` in the output) - the document folders of the kinds chosen; next to them - what
     the project already has (**example:** documents in `doc/`, not in `docs/`);
   - **update** - the values are already in the project's `documents.md`, we do not ask them; only gaps that are not
     there (`warning` in the output);
   - **would overwrite a file that is not in the kit** (the project's own file with the same name) - ask, do not
     overwrite;
   - **own skill folder** in `.claude/skills/` with the name of a kit skill (`own folder` in the output) - ask; the
     script leaves it alone and sets no link;
   - **old place** (`old place` in the output) - kit scripts of an earlier install outside `<docs>/tools/`: ask whether
     they can be deleted;
   - **old settings file** (`old file` in the output) - `<docs>/tests-settings.md` of an earlier install: ask whether
     it can be deleted; norms in it that are not the defaults - show them in the talk about the goals (step 4);
   - **the goals of the new work** of each kind - "Agreed" as "Initial"? (step 4);
   - **issues files** (`ISSUES` of the kinds chosen, `ISSUES-COMMON`) are already there - open them and compare with the
     form of the skill `/tests-issues`; another form -> ask whether to bring them to it; by default - leave them alone
     (step 5).
3. **Install:** `tests-install.py <project> <kinds> <key>=<value> ... --write` - only the keys the human named
   differently from the default or from the project's `documents.md`. The project's own file with the same name is not
   overwritten - first the human renames or moves it. The script connects the kit skills with links
   `.claude/skills/<skill>` -> `<docs>/skills/<skill>`: on Windows and on a Windows drive under WSL - a junction,
   otherwise - a symlink.
4. **The main file of each kind** - skill `/tests-main <MAIN> <PLAN> <VIOLATIONS>`, the paths - from the project's
   `documents.md`:
   - no file - create it;
   - there is one - bring it to its form; what does not fit the sections - into "Other", nothing is lost;
   - a new work with its own "Goals": "Initial" - the default norms of the rules; "Agreed" - after the talk with the
     human, ask the norms again.
5. **Issues files** - only if the human allowed it: skill `/tests-issues <ISSUES> <ISSUES-COMMON>`, the section
   "A file in another form - bring it to the form".
6. **Old place, old settings file** - the human allowed it: delete these files and fix the links to them in the
   project's documents (**example:** `tools/test-docs.py` -> `docs/tools/test-docs.py`); the project's own files in
   `tools/` stay.
7. **Summary for the human:** the release number - in the project before and now (`release` in the output); what was
   installed and where, which values are not the defaults, what was overwritten, which skills are connected; what
   happened to the main files - created or brought to the form, the number of the new work, what went into "Other";
   the issues files - brought to the form or left alone. The commit - the human.

To change later: the documents folder - `/tests-install` again with the same kinds and `<key>=<value>`; a norm - in
the "Goals" of the work, the column "Agreed", after the talk with the human.
