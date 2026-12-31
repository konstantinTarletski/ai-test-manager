#!/usr/bin/env python3
# file version 2.2.0-dev.1
"""tests-install: put the test kit into a project, or update it there, with the project's values in the gaps.

A gap is a value the project sets: in the kit files it stands between <!-- SET: <key> --> and <!-- /SET -->.
The gap is the documents folder (docs); its default is in the kit's documents.md, the project's value - in its
<docs>/documents.md, taken again on every update. The coverage norms are not gaps: they are the goals of a work in
the main file of the kind (the skill tests-work).

The value of a key, first found wins:
  1. key=value on the command line;
  2. the project's <docs>/documents.md, when there is one;
  3. the kit's default.

Layout - where the files of a kind and the documents of its part go (<part docs>), one for the whole <docs>:
  kinds - each kind in its folder <docs>/<kind>/; flat - everything right in <docs> (one kind, the documents in the
  repository of that part). Which one a project has - by where <kind>-test-flow.md lies.
  Recommended: nothing installed yet - flat for one kind, kinds for several; kind folders - kinds; flat and only the
  same kinds - flat; flat and a new kind - kinds: the flat kinds move into their folders (their kit files and their
  documents: main file, quality, works, issues), the links in all .md under <docs> are fixed, links from outside
  <docs> are only listed. Kind folders -> flat is not done.
  Without --write it prints the trees: now, recommended and the other way, when there is a choice. With --write the
  recommended layout is taken, unless --layout says otherwise; a move needs --layout=kinds said.
  Flat: the links of the kind files to the common ones lose their ../ (../documents.md -> documents.md).

What goes where (the kit is the repository this script is in), for each kind installed:
  <kit>/release/**          -> <project>/<docs>/**  without the folders of the kinds not chosen: the common kit files,
                                                    skills/ and tools/ (all scripts), the kind's own ones in
                                                    <part docs>
  <project>/.claude/skills/<skill>  - a link to <project>/<docs>/skills/<skill>, for every kit skill, so that
                                      Claude Code finds it; a junction on Windows and on a Windows drive under WSL,
                                      a symlink elsewhere; a real folder of that name is left alone; a link there into
                                      <docs>/skills/ to a skill the kit has no more is removed, such a folder in
                                      <docs>/skills/ is only listed
Several kinds - one set: the files they share are the same, each is written once.
Only the settings of the kinds installed are shown (the others keep their values in the files).
Every kit file carries the release number (file version 2.1.0-dev.5 for a build, 2.1.0 for the release);
it prints the number in the project and in the kit.

Usage:
  python3 -I <kit>/tools/tests-install.py <project> <kind>... | all [key=value ...] [--layout=flat|kinds]
                                          [--from=build] [--write]
      project: a Linux path, ~/..., or a Windows one (C:\\CODE\\x - under WSL it becomes /mnt/c/CODE/x);
      kind: backend, frontend, e2e - the kinds of [kinds] in src/vars.toml; all - every kind;
      without --write: only prints what it would do - the layout, new files, files it would overwrite, files
      already the same, files it would move;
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
SET_MARK = re.compile(r"<!-- SET: ([a-z][a-z0-9_.-]*) -->(.*?)<!-- /SET -->")  # not <key>, as text describes it
VARS = KIT / "src" / "vars.toml"
LAYOUTS = ("flat", "kinds")
LINK = re.compile(r"(\]\()([^)\s]+)(\))")  # a markdown link target
SKIP_DIRS = {"node_modules", "build", "dist", "target", "out"}  # never searched for links from outside <docs>
WINDOWS_PATH = re.compile(r"^([A-Za-z]):[\\/](.*)$")  # C:\CODE\my-project


def project_path(given):
    """The project folder as given: a Linux path, ~/..., or a Windows one - outside Windows (WSL) it becomes its
    /mnt/ path: by wslpath, without it - /mnt/<drive>/..."""
    found = WINDOWS_PATH.match(given)
    if found and os.name != "nt":
        try:
            given = subprocess.run(["wslpath", "-u", given], capture_output=True, text=True, check=True).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            given = f"/mnt/{found[1].lower()}/{found[2].replace(chr(92), '/')}"
    return Path(given).expanduser().resolve()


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
    """The files one kind needs: (where, rel) -> kit file; where is docs (under <docs>). The common part (everything
    outside the folders of the kinds) and the folder of this kind - as release/ lays them out, and the same from
    build/ (flat there: <kind>-*.md go into <kind>/)."""
    files = {}
    all_kinds = list(variables.get("kinds", {}))
    if source_name == "release":
        base = KIT / "release"
        for path in sorted(base.rglob("*")):
            rel_path = path.relative_to(base).as_posix()
            if path.is_file() and (rel_path.split("/")[0] not in all_kinds or rel_path.startswith(f"{kind}/")):
                files[("docs", rel_path)] = path
        return files
    build, rel = KIT / "build", variables.get("release", {})
    for path in sorted(build.rglob("*")):
        name = path.relative_to(build).as_posix()
        parts = name.split("/")
        shared = (
            name in rel.get("common", [])
            or parts[0] == "skills"
            and len(parts) > 2
            and parts[1] in rel.get("skills", [])
        )
        if path.is_file() and shared:
            files[("docs", name)] = path
        elif path.is_file() and len(parts) == 1 and name.startswith(f"{kind}-"):
            files[("docs", f"{kind}/{name}")] = path
    for script in rel.get("tools", []) + [s for k in all_kinds for s in variables["kinds"][k].get("tools", [])]:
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


def place_of(base, kind):
    """Where a kind is installed: kinds - <docs>/<kind>/<kind>-test-flow.md, flat - <docs>/<kind>-test-flow.md."""
    if (base / kind / f"{kind}-test-flow.md").is_file():
        return "kinds"
    if (base / f"{kind}-test-flow.md").is_file():
        return "flat"
    return None


def layout_options(places, kinds):
    """(recommended, the other way or None); places - kind -> place, for the kinds installed now."""
    present = set(places.values())
    if not present:
        return ("flat", "kinds") if len(kinds) == 1 else ("kinds", "flat")
    if present == {"kinds"}:
        return "kinds", None
    if present == {"flat"} and set(kinds) <= set(places):
        return "flat", None
    return "kinds", ("flat" if present == {"flat"} else None)


def kind_entries(base, kind, kit_names):
    """The entries of a flat kind right in <docs>: its kit files and its documents - main file, quality, works,
    issues; other files of the project are not touched."""
    patterns = [
        rf"{kind}-testing\.md",
        rf"{kind}-testing-quality-.+\.md",
        rf"{kind}-work-\d+-.+",
        rf"project-issues-{kind}\.md",
    ]
    return sorted(p for p in base.iterdir() if p.name in kit_names or any(re.fullmatch(x, p.name) for x in patterns))


def works_of(folder, kind):
    """The work folders of a kind in its part folder."""
    if not folder.is_dir():
        return []
    return sorted(p.name for p in folder.iterdir() if p.is_dir() and re.fullmatch(rf"{kind}-work-\d+-.+", p.name))


def tree(docs, kinds, layout_of, works, new_kinds):
    """A short tree: the common files, then each kind - its files and its work folders; notes on the right."""
    rows = [(1, f"{docs}/", ""), (2, "documents.md terms.md ...", "common"), (2, "skills/ tools/", "")]
    for kind in kinds:
        depth = 2
        if layout_of(kind) == "kinds":
            rows.append((2, f"{kind}/", ""))
            depth = 3
        new = kind in new_kinds
        rows.append((depth, f"{kind}-*.md", "rules, main file" + ("" if new else ", quality, issues")))
        for work in works.get(kind, []):
            rows.append((depth, f"{work}/", "work: plans, violations reports"))
        if not works.get(kind):
            rows.append((depth, f"{kind}-work-1-<date>/", f"work, comes with /tests-work {kind}"))
    width = max(2 * depth + len(text) for depth, text, note in rows) + 2
    return [f"{'  ' * depth + text:{width}}{'<- ' + note if note else ''}".rstrip() for depth, text, note in rows]


def new_place(path, moves):
    """Where a path is after the moves: the moved entry itself or something inside a moved folder."""
    for old, new in moves.items():
        if path == old:
            return new
        if old in path.parents:
            return new / path.relative_to(old)
    return path


def fixed_links(text, old_file, new_file, moves):
    """The text with the relative links fixed for the moves: each link is resolved from the old place of the file;
    a link that still leads to the same place is kept as it is."""

    def fix(match):
        target = match[2]
        if re.match(r"[a-z][a-z0-9+.-]*:|#|/", target, re.IGNORECASE):
            return match[0]
        rel, hash_, anchor = target.partition("#")
        old_target = Path(os.path.normpath(old_file.parent / rel))
        if not rel or not old_target.exists():
            return match[0]
        new_target = new_place(old_target, moves)
        if Path(os.path.normpath(new_file.parent / rel)) == new_target:
            return match[0]
        new_rel = os.path.relpath(new_target, new_file.parent).replace(os.sep, "/")
        if rel.endswith("/") and not new_rel.endswith("/"):
            new_rel += "/"
        return f"{match[1]}{new_rel}{hash_}{anchor}{match[3]}"

    return LINK.sub(fix, text)


def outside_links(project, base, moves):
    """The .md files of the project outside <docs> that name a moved entry by its path (docs/backend-testing.md)."""
    names = {f"{base.name}/{old.name}" for old in moves}
    found = []
    for root, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in SKIP_DIRS and Path(root, d) != base]
        for name in files:
            if name.endswith(".md"):
                path = Path(root, name)
                text = path.read_text(encoding="utf-8", errors="replace")
                hits = sorted(n for n in names if n in text)
                if hits:
                    found.append((path.relative_to(project).as_posix(), hits))
    return found


def move_kinds(base, moves):
    """Move the flat kinds into their folders and fix the links in all .md under <docs> - the texts are read
    before the moves, written after them, with their own line endings."""
    texts = {}
    for path in sorted(base.rglob("*.md")):
        text = path.read_bytes().decode("utf-8")
        new_file = new_place(path, moves)
        fixed = fixed_links(text, path, new_file, moves)
        if fixed != text:
            texts[new_file] = fixed
    for old, new in moves.items():
        new.parent.mkdir(parents=True, exist_ok=True)
        old.rename(new)
    for path, text in texts.items():
        path.write_bytes(text.encode("utf-8"))
    return texts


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
    if os.path.islink(path) or getattr(os.path, "isjunction", lambda p: False)(path):
        return True
    return os.name == "nt" and path.exists() and os.path.normcase(os.path.realpath(path)) != os.path.normcase(path)


def same_place(a, b, windows_drive):
    """Two paths lead to one place; on a Windows drive the case does not count (C:\\code and /mnt/c/CODE)."""
    a, b = os.path.normcase(os.path.realpath(a)), os.path.normcase(os.path.realpath(b))
    return a.lower() == b.lower() if windows_drive else a == b


def make_link(link, target, way):
    link.parent.mkdir(parents=True, exist_ok=True)
    if way == "junction":
        import _winapi

        _winapi.CreateJunction(str(target), str(link))
    elif way == "wsl-junction":

        def win(path):
            done = subprocess.run(["wslpath", "-w", str(path)], capture_output=True, text=True, check=True)
            return done.stdout.strip()

        command = ["cmd.exe", "/c", "mklink", "/J", win(link), win(target)]
        done = subprocess.run(command, cwd=link.parent, capture_output=True, text=True, check=False)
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


def kit_skills(files):
    return {
        rel.split("/")[1]
        for where, rel in files
        if where == "docs" and rel.startswith("skills/") and rel.count("/") > 1
    }


def link_plan(project, docs, files, windows_drive):
    """Kit skill -> (link, target, state): new, same, relink (a link to somewhere else), own (a real folder);
    then the old links - into <docs>/skills/ to a skill the kit has no more (left by an earlier release)."""
    plan = []
    skills = kit_skills(files)
    for skill in sorted(skills):
        link, target = project / ".claude" / "skills" / skill, project / docs / "skills" / skill
        if not os.path.lexists(link):
            state = "new"
        elif is_link(link):
            state = "same" if same_place(link, target, windows_drive) else "relink"
        else:
            state = "own"
        plan.append((link, target, state))
    folder = project / ".claude" / "skills"
    for link in sorted(folder.iterdir()) if folder.is_dir() else []:
        if (
            link.name not in skills
            and is_link(link)
            and same_place(os.path.dirname(os.path.realpath(link)), project / docs / "skills", windows_drive)
        ):
            plan.append((link, None, "old"))
    return plan


def old_skill_folders(project, docs, files):
    """Folders in <docs>/skills/ of a skill the kit has no more."""
    folder = project / docs / "skills"
    skills = kit_skills(files)
    return [p for p in sorted(folder.iterdir()) if p.is_dir() and p.name not in skills] if folder.is_dir() else []


BUILD_MARK = r"<!-- (?:BUILD|FROM|/FROM)\b(?:(?!-->).)*-->"


def filled(path, values, kind=None, flat=False):
    """The text with the project's values in the gaps; a build/ file also loses its marks for the reader; a kind
    file (kind given) - its links to the common files: laid flat - without ../, in the folder of its kind - with it
    (release/ has it already, build/ does not: all files are in one folder there)."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    text = re.sub(BUILD_MARK, "", re.sub(rf"^[ \t]*{BUILD_MARK}[ \t]*\n", "", text, flags=re.MULTILINE))
    text = SET_MARK.sub(lambda m: f"<!-- SET: {m[1]} -->{values[m[1]]}<!-- /SET -->", text)
    if not kind:
        return text
    if flat:
        return text.replace("](../", "](")

    def fix(link):
        own = re.match(rf"{re.escape(kind)}-|\.\./|#|/|[a-z][a-z0-9+.-]*:", link[2], re.IGNORECASE)
        return link[0] if own else f"{link[1]}../{link[2]}{link[3]}"

    return LINK.sub(fix, text)


def main():
    args = sys.argv[1:]
    write = "--write" in args
    source_name = next((a.split("=", 1)[1] for a in args if a.startswith("--from=")), "release")
    layout_given = next((a.split("=", 1)[1] for a in args if a.startswith("--layout=")), None)
    given = dict(a.split("=", 1) for a in args if "=" in a and not a.startswith("--"))
    places = [a for a in args if "=" not in a and not a.startswith("--")]
    unknown = [
        a
        for a in args
        if a.startswith("--") and a != "--write" and not a.startswith("--from=") and not a.startswith("--layout=")
    ]
    if len(places) < 2 or unknown or source_name not in ("release", "build") or layout_given not in (None, *LAYOUTS):
        sys.exit(__doc__)

    variables = kit_variables()
    all_kinds = list(variables.get("kinds", {}))
    project, kinds = project_path(places[0]), places[1:]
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
        found = [p for deep in ("*", "*/*") for p in sorted(project.glob(f"{deep}/{SETTINGS}")) if carries_gaps(p)]
        if len(found) > 1:
            fail(f"several kit copies: {', '.join(str(p.relative_to(project)) for p in found)} - give docs=<folder>")
        docs = found[0].parent.relative_to(project).as_posix() if found else defaults["docs"]
    own = project / docs / SETTINGS
    project_values = gap_values(own) if carries_gaps(own) else {}
    for key in sorted(set(project_values) - set(defaults)):
        print(
            f"warning   {key} = {project_values[key]} of {own.relative_to(project)} is not in the kit any more - lost"
        )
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
    if not docs or "\\" in docs or any(part in ("", ".", "..") for part in docs.split("/")):
        fail(f"docs must be a folder inside the project (docs, code-writing/tests), not {docs!r}")

    print(f"kit       {KIT / source_name}, kinds: {', '.join(kinds)}")
    number = re.compile(r"file version (\d[\w.-]*?)(?: -->|\s|$)")

    def release_number(path):
        found = number.search(path.read_text(encoding="utf-8")[:3000]) if path.exists() else None
        return found[1] if found else "none"

    print(f"release   project {release_number(own)} -> new {release_number(settings)}")
    print(f"project   {project}")
    print(f"settings  {'from ' + str(own.relative_to(project)) if project_values else 'new, kit defaults'}")
    for key, value in values.items():
        if not of_kinds(key):
            continue  # the other kinds' settings keep their values in the files, they are not shown or asked
        mark = "" if value == defaults[key] else f"   (default {defaults[key]})"
        print(f"  {key} = {value}{mark}")

    # Layout: which one there is, which one to take, the trees when there is a choice.
    base = project / docs
    installed = {k: p for k in all_kinds if (p := place_of(base, k))}
    recommended, other = layout_options(installed, kinds)
    layout = layout_given or recommended
    if layout == "flat" and "kinds" in installed.values():
        fail("the kinds are in their folders already - kind folders -> flat is not done")
    flat_kinds = [k for k, p in installed.items() if p == "flat"] if layout == "kinds" else []
    if flat_kinds and write and layout_given != "kinds":
        fail(f"{', '.join(flat_kinds)} would move into {docs}/<kind>/ - say --layout=kinds, or --layout=flat")
    after = [k for k in all_kinds if k in installed or k in kinds]
    works_now = {k: works_of(base / k if p == "kinds" else base, k) for k, p in installed.items()}
    new_kinds = [k for k in kinds if k not in installed]
    if other:
        print("layout    a choice:")
        if installed:
            print("now:")
            print("\n".join(tree(docs, list(installed), installed.get, works_now, [])))
        else:
            print(f"now:      no test rules in {docs}/" + ("" if base.is_dir() else f" (no {docs}/ folder yet)"))
        moving = [k for k, p in installed.items() if p == "flat"]

        def note(way):
            one = len(moving) == 1
            if way == "kinds" and moving:
                return f" ({', '.join(moving)} {'moves' if one else 'move'} into {docs}/<kind>/, links fixed)"
            if way == "flat" and moving:
                return f" ({', '.join(moving)} {'stays' if one else 'stay'} as {'it is' if one else 'they are'})"
            return ""

        for title, way in (("recommended", recommended), ("or", other)):
            print(f"{title} - {'flat' if way == 'flat' else 'kind folders'}{note(way)}:")
            print("\n".join(tree(docs, after, lambda k, way=way: way, works_now, new_kinds)))
        print(f"layout    {layout}{' (given)' if layout_given else ' (recommended)'}")
    else:
        print(f"layout    {layout}")

    kit_names = {
        k: {rel.split("/", 1)[1] for (where, rel) in kind_files(source_name, k, variables) if rel.startswith(f"{k}/")}
        for k in flat_kinds
    }
    moves = {e: base / k / e.name for k in flat_kinds for e in kind_entries(base, k, kit_names[k])}
    taken = [new for new in moves.values() if new.exists()]
    if taken:
        fail(f"would move onto files that are there already: {', '.join(str(p.relative_to(project)) for p in taken)}")
    if moves:
        print(f"move      {len(moves)}")
        for old, new in moves.items():
            print(f"  {old.relative_to(project).as_posix()} -> {new.relative_to(project).as_posix()}")
        outside = outside_links(project, base, moves)
        if outside:
            print("links from outside the documents folder - fix by hand:")
            for rel, hits in outside:
                print(f"  {rel}: {', '.join(hits)}")
        if write:
            fixed = move_kinds(base, moves)
            print(f"moved     {len(moves)}, links fixed in {len(fixed)} files")

    def now_place(target):
        """Where a target of the new layout is now - before the moves (they are only planned without --write)."""
        if write:
            return target
        for old, new in moves.items():
            if target == new or new in target.parents:
                return old / target.relative_to(new)
        return target

    plan = {"new": [], "overwrite": [], "same": []}
    for (where, rel), path in files.items():
        first, _, rest = rel.partition("/")
        kind = first if first in all_kinds else None
        flat = layout == "flat" and kind is not None
        target = base / (rest if flat else rel)
        current = now_place(target)
        text = filled(path, values, kind, flat) if path.suffix == ".md" else None
        if not current.exists():
            state = "new"
        elif text is not None:
            state = "same" if current.read_text(encoding="utf-8").replace("\r\n", "\n") == text else "overwrite"
        else:
            state = "same" if current.read_bytes() == path.read_bytes() else "overwrite"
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

    way = link_way(project)
    print(f"skill links in .claude/skills/ ({way}):")
    for link, target, state in link_plan(project, docs, files, way != "symlink"):
        rel = link.relative_to(project).as_posix()
        note = {
            "new": "new",
            "same": "same",
            "relink": "relink (points elsewhere now)",
            "own": "own folder - left alone, not linked",
            "old": "old - no such skill in the kit, the link is removed",
        }[state]
        print(f"  {rel:40} {note}")
        if write and state in ("new", "relink", "old"):
            if state in ("relink", "old"):
                remove_link(link)
            if state != "old":
                make_link(link, target, way)
    old = old_skill_folders(project, docs, files)
    if old:
        print("old skill folders - no such skill in the kit; delete after the human's yes:")
        for folder in old:
            print(f"  {folder.relative_to(project).as_posix()}")
    print("written" if write else "nothing written - run again with --write")


if __name__ == "__main__":
    main()
