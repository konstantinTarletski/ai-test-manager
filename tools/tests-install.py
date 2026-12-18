#!/usr/bin/env python3
"""tests-install: put the test kit into a project, or update it there, with the project's values in the gaps.

A gap is a value the project sets: in the kit files it stands between <!-- SET: <key> --> and <!-- /SET -->.
The gaps are the document folders (docs, docs.<kind>); their defaults are in the kit's documents.md, the project's
values - in its <docs>/documents.md, taken again on every update. The coverage norms are not gaps: they are the
goals of a work in the main file of the kind (the skill tests-main).

The value of a key, first found wins:
  1. key=value on the command line;
  2. the project's <docs>/documents.md, when there is one;
  3. the kit's default.

What goes where (the kit is the repository this script is in), for each kind installed:
  <kit>/release/<kind>/**  -> <project>/<docs>/**   the kit files, the scripts in <docs>/tools/
  <project>/.claude/skills/<skill>  - a link to <project>/<docs>/skills/<skill>, for every kit skill, so that
                                      Claude Code finds it; a junction on Windows and on a Windows drive under WSL,
                                      a symlink elsewhere; a real folder of that name is left alone
Several kinds - one set: the files they share are the same, each is written once.
Only the settings of the kinds installed are shown (the others keep their values in the files).
Every kit file carries the release number (kit 2.0-dev.3 for a build, kit 2.0 for the release); it prints the
number in the project and in the kit.
Old places: a kit script in <project>/tools/ (where an older kit put them) is listed, never touched - the skill asks
the human, deletes it and fixes the links to it in the project's documents. The same for an old file: the settings
file <docs>/tests-settings.md of an older kit (its values are still read when documents.md has none).

Usage:
  python3 -I <kit>/tools/tests-install.py <project> <kind>... | all [key=value ...] [--from=build] [--write]
      kind: backend, frontend, e2e - the kinds of [kinds] in src/vars.toml; all - every kind;
      without --write: only prints what it would do - new files, files it would overwrite, files already the same;
      --from=build takes the Russian build/ and tools/ by [release] of src/vars.toml instead of release/ (to check
      the kit itself)
"""

import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SETTINGS = "documents.md"  # the kit file that carries the gaps
OLD_SETTINGS = "tests-settings.md"  # the settings file of an older kit
SET_MARK = re.compile(r"<!-- SET: ([a-z][a-z0-9_.-]*) -->(.*?)<!-- /SET -->")  # not <key>, as text describes it
VARS = KIT / "src" / "vars.toml"


def fail(message):
    sys.exit(f"tests-install: {message}")


def gap_values(path):
    """The values of the gaps in a file: key -> value; one key with two values is an error."""
    values = {}
    for key, value in SET_MARK.findall(path.read_text(encoding="utf-8")):
        if values.setdefault(key, value) != value:
            fail(f"{path}: {key} has two values, {values[key]} and {value}")
    return values


def kit_variables():
    return tomllib.loads(VARS.read_text(encoding="utf-8")) if VARS.exists() else {}


def kind_files(source_name, kind, variables):
    """The files of one kind: (where, rel) -> kit file; where is docs (under <docs>) or tools (under tools/)."""
    files = {}
    if source_name == "release":
        base = KIT / "release" / kind
        for path in sorted(base.rglob("*")):
            if path.is_file():
                files[("docs", path.relative_to(base).as_posix())] = path
        return files
    build, rel = KIT / "build", variables.get("release", {})
    for path in sorted(build.rglob("*")):
        name = path.relative_to(build).as_posix()
        parts = name.split("/")
        shared = name in rel.get("common", []) or parts[0] == "skills" and len(parts) > 2 and parts[1] in rel.get("skills", [])
        if path.is_file() and (shared or len(parts) == 1 and name.startswith(f"{kind}-")):
            files[("docs", name)] = path
    for script in rel.get("tools", []) + variables["kinds"][kind].get("tools", []):
        files[("docs", f"tools/{script}")] = KIT / "tools" / script
    return files


def kit_files(source_name, kinds, variables):
    """The files of the kinds together; a file two kinds share must be the same in both."""
    files = {}
    for kind in kinds:
        for key, path in kind_files(source_name, kind, variables).items():
            if key in files and files[key].read_bytes() != path.read_bytes():
                fail(f"{key[0]}/{key[1]} differs between kinds: {files[key]} and {path} - run ai-build.py pack")
            files.setdefault(key, path)
    return files


def link_way(project):
    """junction - Windows; wsl-junction - a Windows drive under WSL (Windows programs follow it too); symlink - else."""
    if os.name == "nt":
        return "junction"
    try:
        wsl = "microsoft" in Path("/proc/version").read_text(encoding="utf-8").lower()
    except OSError:
        wsl = False
    return "wsl-junction" if wsl and str(project).startswith("/mnt/") else "symlink"


def is_link(path):
    """A symlink or a junction (a junction is a symlink under WSL; on Windows it resolves to another path)."""
    if os.path.islink(path):
        return True
    return os.name == "nt" and path.exists() and os.path.normcase(os.path.realpath(path)) != os.path.normcase(path)


def make_link(link, target, way):
    link.parent.mkdir(parents=True, exist_ok=True)
    if way == "junction":
        import _winapi
        _winapi.CreateJunction(str(target), str(link))
    elif way == "wsl-junction":
        def win(path):
            done = subprocess.run(["wslpath", "-w", str(path)], capture_output=True, text=True, check=True)
            return done.stdout.strip()
        done = subprocess.run(["cmd.exe", "/c", "mklink", "/J", win(link), win(target)], cwd=link.parent,
                              capture_output=True, text=True)
        if done.returncode:
            fail(f"mklink /J {link}: {done.stdout.strip()} {done.stderr.strip()}")
    else:
        os.symlink(os.path.relpath(target, link.parent), link)


def remove_link(link):
    """Only the link, never what it points to."""
    try:
        os.unlink(link)
    except (IsADirectoryError, PermissionError):
        os.rmdir(link)  # a junction on Windows


def link_plan(project, docs, files):
    """Kit skill -> (link, target, state): new, same, relink (a link to somewhere else), own (a real folder)."""
    plan = []
    skills = {rel.split("/")[1] for where, rel in files if where == "docs" and rel.startswith("skills/") and rel.count("/") > 1}
    for skill in sorted(skills):
        link, target = project / ".claude" / "skills" / skill, project / docs / "skills" / skill
        if not os.path.lexists(link):
            state = "new"
        elif is_link(link):
            same = os.path.normcase(os.path.realpath(link)) == os.path.normcase(os.path.realpath(target))
            state = "same" if same else "relink"
        else:
            state = "own"
        plan.append((link, target, state))
    return plan


BUILD_MARK = r"<!-- (?:BUILD|FROM|/FROM)\b(?:(?!-->).)*-->"


def filled(path, values):
    """The text with the project's values in the gaps; a build/ file also loses its marks for the reader."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    text = re.sub(BUILD_MARK, "", re.sub(rf"^[ \t]*{BUILD_MARK}[ \t]*\n", "", text, flags=re.M))
    return SET_MARK.sub(lambda m: f"<!-- SET: {m[1]} -->{values[m[1]]}<!-- /SET -->", text)


def main():
    args = sys.argv[1:]
    write = "--write" in args
    source_name = next((a.split("=", 1)[1] for a in args if a.startswith("--from=")), "release")
    given = dict(a.split("=", 1) for a in args if "=" in a and not a.startswith("--"))
    places = [a for a in args if "=" not in a and not a.startswith("--")]
    unknown = [a for a in args if a.startswith("--") and a != "--write" and not a.startswith("--from=")]
    if len(places) < 2 or unknown or source_name not in ("release", "build"):
        sys.exit(__doc__)

    variables = kit_variables()
    all_kinds = list(variables.get("kinds", {}))
    project, kinds = Path(places[0]).resolve(), places[1:]
    kinds = all_kinds if kinds == ["all"] else kinds
    for kind in kinds:
        if kind not in all_kinds:
            fail(f"unknown kind {kind}; kinds: {', '.join(all_kinds)}, or all")
    if not project.is_dir():
        fail(f"no project folder {project}")
    files = kit_files(source_name, kinds, variables)
    settings = files.get(("docs", SETTINGS))
    if settings is None:
        fail(f"no {SETTINGS} in {source_name} of the kit {KIT}")

    defaults = gap_values(settings)
    for key in given:
        if key not in defaults:
            fail(f"unknown key {key}; keys: {', '.join(defaults)}")
    def carries_gaps(path):
        return path.is_file() and "<!-- SET: docs -->" in path.read_text(encoding="utf-8")

    docs = given.get("docs")
    if docs is None:
        found = [p for p in sorted(project.glob(f"*/{SETTINGS}")) if carries_gaps(p)]
        found = found or [p for p in sorted(project.glob(f"*/{OLD_SETTINGS}")) if carries_gaps(p)]
        if len(found) > 1:
            fail(f"several kit copies: {', '.join(str(p.relative_to(project)) for p in found)} - give docs=<folder>")
        docs = found[0].parent.name if found else defaults["docs"]
    own = project / docs / SETTINGS
    if not carries_gaps(own) and carries_gaps(project / docs / OLD_SETTINGS):
        own = project / docs / OLD_SETTINGS  # an older kit: its settings file still holds the values
    project_values = gap_values(own) if carries_gaps(own) else {}
    project_values = {key: value for key, value in project_values.items() if key in defaults}

    def of_kinds(key):
        """A setting of the kinds installed: the documents folder, and docs.<kind> and <kind>.* of each kind."""
        return key == "docs" or any(key == f"docs.{kind}" or key.startswith(f"{kind}.") for kind in kinds)

    if project_values:
        for key in filter(of_kinds, defaults):
            if key not in project_values and key not in given:
                print(f"warning   {key} is not in {own.relative_to(project)} (its SET mark is gone?) - kit default")
    values = {**defaults, **project_values, **given}
    docs = values["docs"]
    if not docs or "/" in docs or "\\" in docs or docs in (".", ".."):
        fail(f"docs must be one folder right in the project root, not {docs!r}")

    print(f"kit       {KIT / source_name}, kinds: {', '.join(kinds)}")
    number = re.compile(r"kit (\d[\w.-]*?)(?: -->|\s|$)")
    def release_number(path):
        found = number.search(path.read_text(encoding="utf-8")[:3000]) if path.exists() else None
        return found[1] if found else "none"
    print(f"release   project {release_number(own)} -> kit {release_number(settings)}")
    print(f"project   {project}")
    print(f"settings  {'from ' + str(own.relative_to(project)) if project_values else 'new, kit defaults'}")
    for key, value in values.items():
        if not of_kinds(key):
            continue  # the other kinds' settings keep their values in the files, they are not shown or asked
        mark = "" if value == defaults[key] else f"   (default {defaults[key]})"
        print(f"  {key} = {value}{mark}")

    plan = {"new": [], "overwrite": [], "same": []}
    for (where, rel), path in files.items():
        target = project / docs / rel
        text = filled(path, values) if path.suffix == ".md" else None
        if not target.exists():
            state = "new"
        elif text is not None:
            state = "same" if target.read_text(encoding="utf-8").replace("\r\n", "\n") == text else "overwrite"
        else:
            state = "same" if target.read_bytes() == path.read_bytes() else "overwrite"
        plan[state].append(target.relative_to(project).as_posix())
        if write and state != "same":
            target.parent.mkdir(parents=True, exist_ok=True)
            if text is not None:
                target.write_text(text, encoding="utf-8", newline="\n")
            else:
                target.write_bytes(path.read_bytes())

    for state, names in plan.items():
        print(f"{state:9} {len(names)}")
        if state != "same":
            for rel in names:
                print(f"  {rel}")

    old = [project / "tools" / rel[6:] for where, rel in files if rel.startswith("tools/")]
    old = [p.relative_to(project).as_posix() for p in old if p.is_file()]
    print(f"old place {len(old)}" + ("   (kit scripts outside <docs>/tools/ - ask, delete, fix links to them)" if old else ""))
    for rel in old:
        print(f"  {rel}")
    old_file = project / docs / OLD_SETTINGS
    print(f"old file  {1 if old_file.is_file() else 0}" + ("   (the settings file of an older kit - ask, delete;"
                                                       " its norms - to the talk about the goals)" if old_file.is_file() else ""))
    if old_file.is_file():
        print(f"  {old_file.relative_to(project).as_posix()}")

    way = link_way(project)
    print(f"skill links in .claude/skills/ ({way}):")
    for link, target, state in link_plan(project, docs, files):
        rel = link.relative_to(project).as_posix()
        note = {"new": "new", "same": "same", "relink": "relink (points elsewhere now)",
                "own": "own folder - left alone, not linked"}[state]
        print(f"  {rel:40} {note}")
        if write and state in ("new", "relink"):
            if state == "relink":
                remove_link(link)
            make_link(link, target, way)
    print("written" if write else "nothing written - run again with --write")


if __name__ == "__main__":
    main()
