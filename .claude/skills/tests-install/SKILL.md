---
name: tests-install
description: Install the test kit into a project or update it there - the kit files into the project's documents folder (the common ones into it, the files of a kind into the kind folder or next to them, flat), the scripts into tools/, the gap (the documents folder) with the project's value, not given by the human - the default; the layout - by kind folders or flat - show it as trees and ask; the main file of each kind - create it without works or bring it to the sample. It does not start a work - that is /tests-work in the project. Installs the test kinds separately or together: backend, frontend, e2e, all. Use when asked to "install the test kit", "set up the test rules", "update the kit in the project". Called as /tests-install <project folder> <kind>... | all, for example /tests-install ~/code/my-project frontend.
---
<!-- file version 2.2.0-dev.1 -->

# /tests-install - install or update the test kit

Parameters - the project folder (the root of the repository we install into) and the test kinds: `backend`,
`frontend`, `e2e`, several separated by spaces or `all`; what is missing - ask. The path - as the human gave it:
`~/code/my-project` or `C:\CODE\my-project`, the script takes both. The kit - three levels above the real skill
folder (`readlink -f`); what is installed - `release/` of the kit into the project's documents folder:
the common part and the folders of the kinds chosen, without the folders of the other kinds. The script -
`python3 -I <kit>/tools/tests-install.py` (below - `tests-install.py`).

The gap - the documents folder `docs`: the common files in it. The default - in the kit's `documents.md`, the
project's value - in its `documents.md`. The coverage norms are not gaps: they are in the "Goals" of a work, the work
is started by `/tests-work` in the project.

The layout - one for the whole documents folder:
- by folders - the files of a kind and the documents of the part in `docs/<kind>/`;
- flat - everything right in `docs/`: one kind, the test documents are in the repository of that part.

The word "kit" is not in the project's files and not in the summary for the human: the number - "file version".

## Steps

1. **What is there:** `tests-install.py <project> <kinds>` - without `--write` it only shows the values, the layout,
   new files, files it would overwrite, the same ones and what it would move.
2. **Questions - in one list**, each with the value we take if the human says nothing:
   - **first install** (`settings  new` in the output) - the documents folder; next to it - what the project already
     has (**example:** documents in `doc/`, not in `docs/`);
   - **update** - the value is already in the project's `documents.md`, we do not ask it; only a gap that is not
     there (`warning` in the output);
   - **layout** (`layout    a choice` in the output) - the trees from the output as they are, the titles - in the
     human's language: "Now", "Recommended", "Or". The script recommends:
     - first install of one kind - flat; say that `documents.md`, `terms.md` and the quality criteria are common: the
       other test kinds take them too, if they are installed later;
     - a kind added to flat - by folders: the kinds already installed move into their folders together with their
       documents, the script fixes the links inside the documents folder; the list of moves (`move`) - show it. The
       links from outside (`links from outside` in the output) - name them: we fix them after the install;
   - **would overwrite a file that is not in the kit** (the project's own file with the same name) - ask, do not
     overwrite;
   - **own skill folder** in `.claude/skills/` with the name of a kit skill (`own folder` in the output) - ask; the
     script leaves it alone and sets no link;
   - **old skill folders** in `<docs>/skills/` - of skills the kit has no more (`old skill folders` in the output) -
     ask, delete after "yes".
3. **Install:** `tests-install.py <project> <kinds> <key>=<value> ... [--layout=flat|kinds] --write` - only the keys
   the human named differently from the default or from the project's `documents.md`; `--layout` - always, when there
   was a choice. The move into folders - only after the human's "yes". The project's own file with the same name is
   not overwritten - first the human renames or moves it. The script connects the kit skills with links
   `.claude/skills/<skill>` -> `<docs>/skills/<skill>`: on Windows and on a Windows drive under WSL - a junction,
   otherwise - a symlink. Old links - to skills the kit has no more (`old` in the output) - the script removes itself.
4. **Links from outside** - there was a move and the script named files outside the documents folder: fix the path
   in them to the new one.
5. **The main file of each kind** - by the skill `tests-work`, already installed in the project
   (`<docs>/skills/tests-work/SKILL.md`), the section "Create the main file": no file - create it without works; there
   is one, but not as in the sample - bring it to the sample. Do not start a new work.
6. **Summary for the human:** the file version - in the project before and now (`release` in the output); the layout;
   what was installed and where, which values are not the defaults, what was overwritten and moved, where the links
   from outside were fixed, which skills are connected and which old links and folders are removed; the main files -
   created, brought to the sample or already like it. The last line - how to start a work, in the human's language:
   `/tests-work <kind>` or a new session "Write the tests by `<path to <kind>-test-flow.md>`". The commit - the human.

To change later: the documents folder - `/tests-install` again with the same kinds and `<key>=<value>`; the flat
layout to folders - `/tests-install` again with `--layout=kinds`; the norms - with a new work (`/tests-work`), the
column "Agreed".
