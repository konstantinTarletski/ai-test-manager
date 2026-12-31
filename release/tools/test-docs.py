#!/usr/bin/env python3
# file version 2.2.0-dev.1
"""Test documents with a date in the name (plans, violations reports, quality) and work folders: names, renames
and totals, the same way in every project.

No file names inside: what to work on is given as a parameter.
- base: a path without the date, for example docs/backend/backend-work-1-2026-12-17/plan.
  Documents of a base: <base>-<YYYY-MM-DD>.md, the second and next of a day <base>-<YYYY-MM-DD>-2.md, -3 ...;
  closed ones end with -success.md or -invalid.md; the active one has neither.
- work folder: <dir>/<kind>-work-<N>-<YYYY-MM-DD>/, N - the next number of the kind; a closed one ends with
  -success (the work is done) or -invalid (a new work started before this one was done); the active one has neither.

Usage:
  python3 -I test-docs.py name <base> [--date=YYYY-MM-DD]
      the name the next document of the base gets; nothing is created
  python3 -I test-docs.py active <base>
      the active document; nothing printed - there is none; exit code 1 - more than one
  python3 -I test-docs.py new <base> --title='<text>' [--date=YYYY-MM-DD]
      create the next document: the first line <!-- file version <number> --> (the version of this script), then
      the title "# <text> <date>"; refused while an active one exists
  python3 -I test-docs.py close <file or work folder> --as=success|invalid [--note='<text>'] [--links=<dir>]...
      rename to ...-success.md or ...-invalid.md (a folder - ...-success or ...-invalid), put the note on its own
      line under the title (files only), fix the links in the .md files under each <dir> (default: the folder of the
      file, the parent of the folder)
  python3 -I test-docs.py work-new <dir> <kind> [--date=YYYY-MM-DD]
      create the next work folder <dir>/<kind>-work-<N>-<date>/; refused while an active one exists
  python3 -I test-docs.py work-active <dir> <kind>
      the active work folder; nothing printed - there is none; exit code 1 - more than one
  python3 -I test-docs.py keep <base> <n>
      keep the n newest documents of the base, delete the older ones
  python3 -I test-docs.py total <file>
      recount the total row of the plan tables: time with AI / actually spent, tests new / changed / deleted, files
  python3 -I test-docs.py steps <base>
      tests new / changed / deleted per step, summed over the done rows of all plans of the base
  python3 -I test-docs.py progress <base>
      for the report to the human: hours and tests per step - done (the done rows of all plans of the base) and left
      in the active plan (its rows not done yet), then the rows of the active plan. What is left outside the plans is
      in the main file ("Next"), it is not counted here
  python3 -I test-docs.py issues <file>
      project issues: sort the open issues by criticality (critical, high, medium, low; unknown last) and rebuild
      the two tables between the "Open" heading and the first issue: a summary by criticality and the list

Issues: section "## Открытые" / "## Open", one issue = one "### " heading with fields "- **<label>:** <value>"
(a field goes on in the lines indented by two spaces). Labels read, Russian / English: Критичность / Criticality,
Риск / Risk, Правка с AI, ч / Fix with AI, h, Вопрос / Question, Подтверждено / Confirmed by.

Tables: the columns are found by the header, Russian or English: Время / Time, Тесты / Tests, Файлов / Files,
Шаг / Step. The first column is done ([x]), the second the row number: 1, 2 are counted, 1.1 is a sub row.
The total row has the first two columns empty and a bold label (**Итого**, **Total**).
Use single quotes around --title and --note: backticks in double quotes are run by the shell.
WARNING in stderr - something in the document is not read and not counted: fix the document (or this script), run again.
"""

import datetime
import os
import re
import sys
from pathlib import Path

CLOSED = ("success", "invalid")
# The file version of this script (its line "# file version <number>" under the first line); a new document gets it
# as its first line. Run from the kit sources (no such line) - no mark.
HEADER = Path(__file__).read_text(encoding="utf-8")[:3000]
VERSION = next(iter(re.findall(r"^# file version (\S+)$", HEADER, re.MULTILINE)), "")
HEAD = {
    "time": ("время", "time"),
    "tests": ("тесты", "tests"),
    "files": ("файлов", "files"),
    "step": ("шаг", "step"),
    "what": ("что делаем", "what we do"),
}


def fail(msg):
    print("ERROR", msg, file=sys.stderr)
    sys.exit(1)


def warn(msg):
    print("WARNING", msg, file=sys.stderr)


def check_folder(folder):
    if not os.path.isdir(folder or "."):
        warn(f"no folder {folder} - is the path right?")


def parse(argv):
    pos, opt = [], {}
    for a in argv:
        if a.startswith("--"):
            k, _, v = a[2:].partition("=")
            opt.setdefault(k, []).append(v)
        else:
            pos.append(a)
    return pos, opt


def read(path):
    return Path(path).read_bytes().decode("utf-8")


def write(path, text):
    Path(path).write_bytes(text.encode("utf-8"))


def docs(base):
    """All documents of a base as (date, n, state, path), oldest first."""
    folder, stem = os.path.split(base)
    folder = folder or "."
    rx = re.compile(re.escape(stem) + r"-(\d{4}-\d{2}-\d{2})(?:-(\d+))?(?:-(success|invalid))?\.md")
    out = []
    if os.path.isdir(folder):
        for f in os.listdir(folder):
            m = rx.fullmatch(f)
            if m:
                out.append((m.group(1), int(m.group(2) or 1), m.group(3) or "", os.path.join(folder, f)))
    return sorted(out)


def next_name(base, date):
    taken = [n for d, n, _, _ in docs(base) if d == date]
    n = max(taken) + 1 if taken else 1
    label = date if n == 1 else f"{date}-{n}"
    return f"{base}-{label}.md", label


def active(base):
    return [p for _, _, state, p in docs(base) if not state]


def today(opt):
    d = opt.get("date", [""])[-1] or datetime.date.today().isoformat()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        fail(f"date is not YYYY-MM-DD: {d}")
    return d


def cmd_name(pos, opt):
    check_folder(os.path.dirname(pos[0]))
    print(next_name(pos[0], today(opt))[0])


def cmd_active(pos, opt):
    check_folder(os.path.dirname(pos[0]))
    found = active(pos[0])
    for p in found:
        print(p)
    if len(found) > 1:
        fail("more than one active document")


def cmd_new(pos, opt):
    base = pos[0]
    title = opt.get("title", [""])[-1]
    if not title:
        fail("--title='<text>' is needed")
    found = active(base)
    if found:
        fail("an active document exists, close it first: " + ", ".join(found))
    path, label = next_name(base, today(opt))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    mark = f"<!-- file version {VERSION} -->\n" if VERSION else ""
    write(path, f"{mark}# {title} {label}\n")
    print(path)


def fix_links(dirs, rx, new):
    for d in dirs:
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith(".md"):
                    p = os.path.join(root, f)
                    t = read(p)
                    t2 = rx.sub(new, t)
                    if t2 != t:
                        write(p, t2)
                        print("links:", p)


def close_folder(path, state, opt):
    path = path.rstrip("/\\")
    parent, name = os.path.split(path)
    if re.search(r"-(success|invalid)$", name):
        fail(f"already closed: {path}")
    if opt.get("note"):
        fail("--note is for files; the note of a work goes into the main file")
    new_path = os.path.join(parent, f"{name}-{state}")
    os.replace(path, new_path)
    print(new_path)
    # the folder name as a whole word: not a part of a longer name, not an already closed one
    rx = re.compile(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])")
    fix_links(opt.get("links") or [parent or "."], rx, f"{name}-{state}")


def cmd_close(pos, opt):
    path = pos[0]
    state = opt.get("as", [""])[-1]
    if state not in CLOSED:
        fail("--as=success or --as=invalid is needed")
    for d in opt.get("links", []):
        if not os.path.isdir(d):
            fail(f"--links: no folder {d}; nothing is renamed")
    if os.path.isdir(path):
        return close_folder(path, state, opt)
    folder, name = os.path.split(path)
    m = re.fullmatch(r"(.+?)(?:-(success|invalid))?\.md", name)
    if not m or not os.path.isfile(path):
        fail(f"no such document: {path}")
    if m.group(2):
        fail(f"already closed: {path}")
    new_name = f"{m.group(1)}-{state}.md"
    new_path = os.path.join(folder, new_name)
    text = read(path)
    note = opt.get("note", [""])[-1]
    if note:
        nl = "\r\n" if "\r\n" in text else "\n"
        lines = text.split(nl)
        i = next((k for k, line in enumerate(lines) if line.startswith("# ")), -1)
        add = ["", note] if i >= 0 else [note, ""]
        if i >= 0 and i + 1 < len(lines) and lines[i + 1].strip():
            add.append("")
        lines[i + 1 : i + 1] = add
        text = nl.join(lines)
    write(path, text)
    os.replace(path, new_path)
    print(new_path)
    # names in a work folder repeat in other works (plan-2026-12-17.md): in the same folder - the bare name,
    # elsewhere - only with the folder name before it
    here = os.path.abspath(folder or ".")
    up = re.escape(os.path.basename(here) + "/" + name)
    for d in opt.get("links") or [folder or "."]:
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith(".md"):
                    p = os.path.join(root, f)
                    t = read(p)
                    if os.path.abspath(root) == here:
                        t2 = re.sub(r"(?<![\w./-])" + re.escape(name), new_name, t)
                    else:
                        t2 = re.sub(r"(?<![\w.-])" + up, os.path.basename(here) + "/" + new_name, t)
                    if t2 != t:
                        write(p, t2)
                        print("links:", p)


def works(d, kind):
    """Work folders of a kind as (N, state, path), by number."""
    rx = re.compile(re.escape(kind) + r"-work-(\d+)-\d{4}-\d{2}-\d{2}(?:-(success|invalid))?")
    out = []
    if os.path.isdir(d):
        for f in os.listdir(d):
            m = rx.fullmatch(f)
            if m and os.path.isdir(os.path.join(d, f)):
                out.append((int(m.group(1)), m.group(2) or "", os.path.join(d, f)))
    return sorted(out)


def cmd_work_new(pos, opt):
    d, kind = pos[0], pos[1]
    all_works = works(d, kind)
    found = [p for _, state, p in all_works if not state]
    if found:
        fail("an active work exists, close it first: " + ", ".join(found))
    n = max((n for n, _, _ in all_works), default=0) + 1
    path = os.path.join(d, f"{kind}-work-{n}-{today(opt)}")
    os.makedirs(path)
    print(path)


def cmd_work_active(pos, opt):
    check_folder(pos[0])
    found = [p for _, state, p in works(pos[0], pos[1]) if not state]
    for p in found:
        print(p)
    if len(found) > 1:
        fail("more than one active work")


def cmd_keep(pos, opt):
    base, n = pos[0], int(pos[1]) if pos[1].isdigit() else 0
    if n < 1:
        fail(f"how many to keep: a number from 1, not {pos[1]}")
    all_docs = docs(base)
    if not all_docs:
        warn(f"no documents {base}-<date>.md - is the path right?")
    for _, _, _, p in all_docs[: max(0, len(all_docs) - n)]:
        os.remove(p)
        print("deleted:", p)


def cells(line):
    s = line.strip()
    if len(s) < 2 or not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in re.split(r"(?<!\\)\|", s[1:-1])]


def tables(lines):
    """(header cells, row indexes) of each table."""
    i = 0
    while i < len(lines) - 1:
        head, sep = cells(lines[i]), cells(lines[i + 1])
        if head and sep and all(re.fullmatch(r":?-{3,}:?", c) for c in sep):
            rows, j = [], i + 2
            while j < len(lines) and cells(lines[j]) is not None:
                rows.append(j)
                j += 1
            yield head, rows
            i = j
        else:
            i += 1


def col(head, key):
    return next((k for k, c in enumerate(head) if c.lower().startswith(HEAD[key])), None)


def num(s):
    s = s.strip()
    return float(s.replace(",", ".")) if re.fullmatch(r"\d+(?:[.,]\d+)?", s) else None


def fmt(x):
    return f"{round(x, 2):g}"


def triple(s):
    parts = [p.strip() for p in s.split("/")]
    if len(parts) == 3 and all(p.isdigit() for p in parts):
        return [int(p) for p in parts]
    return None


def empty(s):
    return s.strip() in ("", "-", "—")


def is_total(c):
    return len(c) > 2 and not c[0] and not c[1] and any(re.fullmatch(r"\*\*.+\*\*", x) for x in c)


def is_row(c):
    return len(c) > 1 and re.fullmatch(r"\d+", c[1]) is not None


def cmd_total(pos, opt):
    path = pos[0]
    text = read(path)
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    changed = found = False
    for head, rows in list(tables(lines)):
        t = col(head, "time")
        if t is None:
            continue
        found = True
        ts, fs = col(head, "tests"), col(head, "files")
        dash = "—" if any("—" in lines[r] for r in rows) else "-"
        est = act = None
        tests, files = None, None
        total_row = None
        for r in rows:
            c = cells(lines[r])
            if is_total(c):
                total_row = r
                continue
            if not is_row(c):
                continue
            parts = c[t].split("/") if t < len(c) else [""]
            e = num(parts[0])
            a = num(parts[1]) if len(parts) > 1 else None
            if len(c) != len(head):
                warn(f"row {c[1]}: {len(c)} cells, the header has {len(head)}")
            if any(num(x) is None and not empty(x) for x in parts):
                warn(f"row {c[1]}: time not read: {c[t]}")
            if ts is not None and ts < len(c) and not triple(c[ts]) and not all(empty(x) for x in c[ts].split("/")):
                warn(f"row {c[1]}: tests not read, new / changed / deleted is needed: {c[ts]}")
            if fs is not None and fs < len(c) and num(c[fs]) is None and not empty(c[fs]):
                warn(f"row {c[1]}: files not read: {c[fs]}")
            if e is not None:
                est = (est or 0) + e
            if a is not None:
                act = (act or 0) + a
            if ts is not None and ts < len(c) and triple(c[ts]):
                tests = [x + y for x, y in zip(tests or [0, 0, 0], triple(c[ts]))]
            if fs is not None and fs < len(c) and num(c[fs]) is not None:
                files = (files or 0) + num(c[fs])
        time_cell = (fmt(est) if est is not None else dash) + (f" / {fmt(act)}" if act is not None else "")
        if est is None and act is None:
            time_cell = ""
        if total_row is None:
            label = "**Итого**" if re.search(r"[а-яА-Я]", "".join(head)) else "**Total**"
            new = [""] * len(head)
            new[2 if len(head) > 2 else 0] = label
            last = rows[-1] if rows else None
            if last is None:
                continue
            lines.insert(last + 1, "| " + " | ".join(new) + " |")
            total_row = last + 1
        c = cells(lines[total_row])
        c += [""] * (len(head) - len(c))
        c[t] = time_cell
        if ts is not None:
            c[ts] = " / ".join(str(x) for x in tests) if tests else ""
        if fs is not None:
            c[fs] = fmt(files) if files is not None else ""
        row = "| " + " | ".join(c) + " |"
        row = row.replace("|  |", "| |")
        while "|  |" in row:
            row = row.replace("|  |", "| |")
        if lines[total_row] != row:
            lines[total_row] = row
            changed = True
        print(row)
    if not found:
        fail(f"no table with a time column in {path}")
    if changed:
        write(path, nl.join(lines))


def cmd_steps(pos, opt):
    sums = {}
    if not docs(pos[0]):
        fail(f"no documents {pos[0]}-<date>.md")
    for _, _, _, path in docs(pos[0]):
        lines = read(path).replace("\r\n", "\n").split("\n")
        found = False
        for head, rows in tables(lines):
            s, ts = col(head, "step"), col(head, "tests")
            if s is None or ts is None:
                continue
            found = True
            for r in rows:
                c = cells(lines[r])
                if not is_row(c) or c[0].lower() != "[x]" or ts >= len(c):
                    continue
                v = triple(c[ts])
                if v:
                    step = c[s].strip() if s < len(c) and c[s].strip() not in ("", "-", "—") else "—"
                    sums[step] = [x + y for x, y in zip(sums.get(step, [0, 0, 0]), v)]
                elif not all(empty(x) for x in c[ts].split("/")):
                    warn(f"{path}, row {c[1]}: tests not read: {c[ts]}")
        if not found:
            warn(f"no step or tests column: {path}")
    order = sorted(sums, key=lambda k: (not k.isdigit(), int(k) if k.isdigit() else 0, k))
    print("step\tnew / changed / deleted")
    for k in order:
        print(f"{k}\t{' / '.join(str(x) for x in sums[k])}")
    total = [sum(v[i] for v in sums.values()) for i in range(3)]
    print(f"total\t{' / '.join(str(x) for x in total)}")


def plan_rows(path):
    """The counted rows of a plan: done, number, what, step, hours estimated and spent (None - not given), tests."""
    out, found = [], False
    lines = read(path).replace("\r\n", "\n").split("\n")
    for head, rows in tables(lines):
        t, ts, s, w = (col(head, key) for key in ("time", "tests", "step", "what"))
        if t is None:
            continue
        found = True
        for r in rows:
            c = cells(lines[r])
            if not is_row(c):
                continue
            c += [""] * (len(head) - len(c))
            parts = c[t].split("/")
            tests = triple(c[ts]) if ts is not None else None
            if any(num(x) is None and not empty(x) for x in parts):
                warn(f"{path}, row {c[1]}: time not read: {c[t]}")
            if ts is not None and tests is None and not all(empty(x) for x in c[ts].split("/")):
                warn(f"{path}, row {c[1]}: tests not read: {c[ts]}")
            out.append(
                {
                    "done": c[0].lower() == "[x]",
                    "n": c[1],
                    "what": c[w] if w is not None else "",
                    "step": c[s] if s is not None and not empty(c[s]) else "-",
                    "estimate": num(parts[0]),
                    "spent": num(parts[1]) if len(parts) > 1 else None,
                    "tests": tests or [0, 0, 0],
                }
            )
    if not found:
        warn(f"no table with a time column: {path}")
    return out


def cmd_progress(pos, opt):
    all_docs = docs(pos[0])
    if not all_docs:
        fail(f"no documents {pos[0]}-<date>.md")
    current = active(pos[0])
    if len(current) > 1:
        fail("more than one active document: " + ", ".join(current))
    sums, plan = {}, []
    for _, _, state, path in all_docs:
        rows = plan_rows(path)
        if not state:
            plan = rows
        for row in rows:
            if not row["done"] and state:
                continue  # moved into the next plan or into "Next"
            s = sums.setdefault(row["step"], {"spent": 0, "left": 0, "done": [0, 0, 0], "todo": [0, 0, 0]})
            spent = row["spent"]
            if row["done"] and spent is None and row["estimate"] is not None:
                warn(f"{path}, row {row['n']}: done, but no hours spent - the estimate is counted")
                spent = row["estimate"]
            s["spent"] += spent or 0
            if not row["done"]:
                if row["estimate"] is None:
                    warn(f"{path}, row {row['n']}: not done and no hours - what is left is not known")
                s["left"] += max(0, (row["estimate"] or 0) - (spent or 0))
            key = "done" if row["done"] else "todo"
            s[key] = [x + y for x, y in zip(s[key], row["tests"])]
    triples = lambda v: " / ".join(str(x) for x in v)
    print("step\thours spent\thours left in the plan\ttests done: new / changed / deleted\ttests left in the plan")
    for k in sorted(sums, key=lambda k: (not k.isdigit(), int(k) if k.isdigit() else 0, k)):
        s = sums[k]
        print(f"{k}\t{fmt(s['spent'])}\t{fmt(s['left'])}\t{triples(s['done'])}\t{triples(s['todo'])}")
    spent, left = (fmt(sum(s[key] for s in sums.values())) for key in ("spent", "left"))
    done, todo = ([sum(s[key][i] for s in sums.values()) for i in range(3)] for key in ("done", "todo"))
    print(f"total\t{spent}\t{left}\t{triples(done)}\t{triples(todo)}")
    print(f"\nplan\t{current[0] if current else 'none is active'}")
    for row in plan:
        hours = " / ".join(fmt(x) if x is not None else "-" for x in (row["estimate"], row["spent"]))
        mark = "[x]" if row["done"] else "[ ]"
        print(f"{mark}\t{row['n']}\t{row['what']}\tstep {row['step']}\t{hours}\t{triples(row['tests'])}")


LEVELS = ["critical", "high", "medium", "low"]
FIELDS = {
    "crit": ("Критичность", "Criticality"),
    "risk": ("Риск", "Risk"),
    "hours": ("Правка с AI, ч", "Fix with AI, h"),
    "question": ("Вопрос", "Question"),
    "confirmed": ("Подтверждено", "Confirmed by"),
}
ISSUE_HEAD = {
    "ru": (
        ["Критичность", "Проблем", "С вопросом", "Правка с AI, ч"],
        ["Проблема", "Критичность", "Риск", "Правка с AI, ч", "Вопрос", "Подтверждено"],
        "**Итого**",
    ),
    "en": (
        ["Criticality", "Issues", "With a question", "Fix with AI, h"],
        ["Issue", "Criticality", "Risk", "Fix with AI, h", "Question", "Confirmed by"],
        "**Total**",
    ),
}


def fields(block):
    out, key = {}, None
    for line in block[1:]:
        m = re.match(r"- \*\*(.+?):\*\*\s*(.*)", line)
        if m:
            key = next((k for k, names in FIELDS.items() if m.group(1) in names), None)
            if key:
                out[key] = m.group(2).strip()
            continue
        if key and line.startswith("  ") and line.strip():
            out[key] += " " + line.strip()
        else:
            key = None
    return out


def slugs(lines):
    seen, out = {}, {}
    for i, line in enumerate(lines):
        m = re.match(r"#{1,6} (.+)", line)
        if m:
            s = re.sub(r"[^\w\- ]", "", m.group(1).strip().lower()).replace(" ", "-")
            n = seen.get(s, 0)
            seen[s] = n + 1
            out[i] = s if n == 0 else f"{s}-{n}"
    return out


def cell(s):
    return (s or "").replace("|", "\\|")


def cmd_issues(pos, opt):
    path = pos[0]
    text = read(path)
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    start = next((i for i, line in enumerate(lines) if re.fullmatch(r"## (Открытые|Open)\s*", line)), None)
    if start is None:
        fail('no section "## Открытые" / "## Open"')
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    first = next((i for i in range(start + 1, end) if lines[i].startswith("### ")), None)
    if first is None:
        print("no open issues")
        return
    blocks, cur = [], None
    for line in lines[first:end]:
        if line.startswith("### "):
            cur = [line]
            blocks.append(cur)
        else:
            cur.append(line)
    for b in blocks:
        while len(b) > 1 and not b[-1].strip():
            b.pop()
    info = [fields(b) for b in blocks]
    for b, f in zip(blocks, info):
        if f.get("crit", "").split(" ")[0].lower() not in LEVELS:
            warn(f"no criticality ({', '.join(LEVELS)}): {b[0][4:]}")
        if (
            not empty(f.get("hours", ""))
            and f["hours"].strip() != "?"
            and num(f["hours"].split(" ")[0].rstrip(";,")) is None
        ):
            warn(f"hours not read: {b[0][4:]}: {f['hours']}")
    rank = lambda k: (
        LEVELS.index(info[k].get("crit", "").split(" ")[0].lower())
        if info[k].get("crit", "").split(" ")[0].lower() in LEVELS
        else len(LEVELS)
    )
    order = sorted(range(len(blocks)), key=rank)
    lang = "ru" if any(re.search(r"\*\*(Критичность|Риск|Вопрос):", "\n".join(b)) for b in blocks) else "en"
    head_sum, head_list, total_label = ISSUE_HEAD[lang]
    body = []
    for k in order:
        body += blocks[k] + [""]
    lines[first:end] = body
    titles = {}
    for i, s in slugs(lines).items():
        if lines[i].startswith("### ") and first <= i:
            titles.setdefault(lines[i][4:].strip(), s)
    sums = {}
    rows = []
    for k in order:
        f, title = info[k], blocks[k][0][4:].strip()
        level = f.get("crit", "").split(" ")[0].lower()
        level = level if level in LEVELS else "?"
        h = num(f.get("hours", "").split(" ")[0].rstrip(";,"))
        q = f.get("question", "").strip()
        has_q = q not in ("", "-", "—")
        s = sums.setdefault(level, [0, 0, 0.0, 0])
        s[0] += 1
        s[1] += has_q
        if h is None:
            s[3] += 1
        else:
            s[2] += h
        rows.append(
            "| "
            + " | ".join(
                [
                    f"[{cell(title)}](#{titles.get(title, '')})",
                    level,
                    cell(f.get("risk")) or "—",
                    fmt(h) if h is not None else "?",
                    cell(q) or "—",
                    cell(f.get("confirmed")) or "—",
                ]
            )
            + " |"
        )

    def hours(s):
        return fmt(s[2]) + (f" + {s[3]} ?" if s[3] else "")

    table = ["| " + " | ".join(head_sum) + " |", "|" + "---|" * len(head_sum)]
    for level in LEVELS + ["?"]:
        if level in sums or level in LEVELS:
            s = sums.get(level, [0, 0, 0.0, 0])
            table.append(f"| {level} | {s[0]} | {s[1]} | {hours(s)} |")
    t = [sum(s[i] for s in sums.values()) for i in range(4)]
    table.append(f"| {total_label} | **{t[0]}** | **{t[1]}** | **{hours(t)}** |")
    table += ["", "| " + " | ".join(head_list) + " |", "|" + "---|" * len(head_list)] + rows
    lines[start + 1 : first] = [""] + table + [""]
    write(path, nl.join(lines))
    print("\n".join(table))


COMMANDS = {
    "name": (cmd_name, 1),
    "active": (cmd_active, 1),
    "new": (cmd_new, 1),
    "close": (cmd_close, 1),
    "keep": (cmd_keep, 2),
    "total": (cmd_total, 1),
    "steps": (cmd_steps, 1),
    "progress": (cmd_progress, 1),
    "issues": (cmd_issues, 1),
    "work-new": (cmd_work_new, 2),
    "work-active": (cmd_work_active, 2),
}

OPTIONS = {"name": {"date"}, "new": {"title", "date"}, "close": {"as", "note", "links"}, "work-new": {"date"}}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        sys.exit(2)
    fn, need = COMMANDS[sys.argv[1]]
    pos, opt = parse(sys.argv[2:])
    if len(pos) < need:
        print(__doc__)
        sys.exit(2)
    unknown = sorted(set(opt) - OPTIONS.get(sys.argv[1], set()))
    if unknown or len(pos) > need:
        fail("not understood: " + ", ".join([f"--{k}" for k in unknown] + pos[need:]) + "; options are --key=value")
    fn(pos, opt)
