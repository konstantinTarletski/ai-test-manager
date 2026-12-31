#!/usr/bin/env python3
# file version 2.2.0-dev.1
"""Static frontend test metrics of one commit, read straight from git objects (no checkout): JavaScript and
TypeScript, any runner with it/test blocks (Jest, Vitest, Jasmine and Karma).

Usage: frontend-testmetrics.py <repo> <commit> [<folder>] [--dump <file>]
  folder - the code folder inside the repository, default: the whole repository; node_modules, dist, build,
           coverage and .angular are skipped.
  --dump - also write every test block (file, name, lines, check, weak) into a JSON file.

A test file - <name>.test.<ext> or <name>.spec.<ext> (js, jsx, ts, tsx, mjs, cjs). Its own code file - the same
name without .test/.spec next to it, or one folder up when the test is in __tests__.
What it counts (the criteria of the quality method): test files and test blocks (it/test; .each - one block),
blocks without a check, blocks that check only "it is there", disabled tests, name schemes, copies of test bodies
and of test data files, code files with a test of their own, shared helpers (code files that only tests import),
element search by role or text against CSS, inner fields of components, real pauses, fake timers, the current time.
The patterns are at the top of the file: a project with other names - fix them there.
WARNING in stderr - the numbers miss something: fix the patterns or the parameters and run again.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

SKIP = re.compile(r"(^|/)(node_modules|dist|build|coverage|\.angular)/")
CODE = re.compile(r"\.(?:[cm]?js|jsx|ts|tsx)$")
TEST = re.compile(r"\.(?:test|spec)\.(?:[cm]?js|jsx|ts|tsx)$")
DATA = re.compile(r"\.json$")
TEST_PLACE = re.compile(r"(^|/)(__tests__|__mocks__|tests?|testing|fixtures?|mocks?)/|test|mock|fixture", re.IGNORECASE)
BLOCK = re.compile(
    r"(?m)^[ \t]*(?:x|f)?(?:it|test)(?:\.(?:each|only|skip|todo|concurrent|sequential|failing|fails))*\s*(?:\(|`)"
)
TITLE = re.compile(r"""\(\s*(['"`])(.*?)\1""", re.DOTALL)
CHECK = re.compile(r"\bexpect\w*\s*[(.]|\bassert\w*\s*[(.]|\.should\w*\s*\(|\bverify\w*\s*\(|toMatchSnapshot")
WEAK = re.compile(r"toBeTruthy\(\)|toBeDefined\(\)|not\.toBeNull\(\)|not\.toBeUndefined\(\)|toBeInstanceOf\(")
WEAK_NAME = re.compile(r"should (be )?creat|renders? without crash", re.IGNORECASE)
DISABLED = re.compile(r"\b(?:xit|xtest|xdescribe|fit|fdescribe)\s*\(|\b(?:it|test|describe)\.(?:skip|only|todo)\b")
BY_ROLE = re.compile(
    r"\b(?:get|find|query)(?:All)?By(?:Role|LabelText|Text|PlaceholderText|DisplayValue|AltText|Title)\s*\("
)
BY_TEST_ID = re.compile(r"\b(?:get|find|query)(?:All)?ByTestId\s*\(")
BY_CSS = re.compile(r"querySelector(?:All)?\s*\(|\bBy\.css\s*\(|\.find\(\s*['\"][.#\[]")
INTERNALS = re.compile(r"componentInstance\.\w+\s*(?:=[^=]|\()|\.instance\(\)|\.state\(|\.setState\(")
PAUSE = re.compile(r"\bsetTimeout\s*\(|\bsleep\s*\(|waitForTimeout\s*\(")
FAKE_TIME = re.compile(r"useFakeTimers|fakeAsync|jasmine\.clock|setSystemTime|mockdate", re.IGNORECASE)
NOW = re.compile(r"\bDate\.now\(\)|new Date\(\s*\)")
IMPORT = re.compile(r"""(?:from\s+|import\s*\(\s*|require\s*\(\s*|import\s+)['"](\.[^'"]+)['"]""")
ALIAS = re.compile(r"""(?:from\s+|import\s*\(\s*|require\s*\(\s*)['"](?:[@~]/|@?(?:app|src)/)""")  # not followed

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("repo")
parser.add_argument("commit")
parser.add_argument("folder", nargs="?", default="")
parser.add_argument("--dump")
options = parser.parse_args()
repo, commit, dump = options.repo, options.commit, options.dump
folder = options.folder.strip("/") + "/" if options.folder.strip("/.") else ""


def warn(message):
    print("WARNING", message, file=sys.stderr)


def git(*a):
    done = subprocess.run(["git", "-C", repo, *a], capture_output=True, check=False)
    if done.returncode:
        sys.exit(f"ERROR git {' '.join(a)}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


def read_blobs(ps):
    if not ps:
        return {}
    proc = subprocess.run(
        ["git", "-C", repo, "cat-file", "--batch"],
        input="".join(f"{commit}:{p}\n" for p in ps).encode(),
        capture_output=True,
        check=True,
    )
    out, i, res = proc.stdout, 0, {}
    for p in ps:
        nl = out.index(b"\n", i)
        header = out[i:nl].split()
        if header[-1] == b"missing":
            warn(f"not read, not counted: {p}")
            i = nl + 1
            continue
        size = int(header[2])
        res[p] = out[nl + 1 : nl + 1 + size]
        i = nl + 1 + size + 1
    return res


ls = ["ls-tree", "-r", "-z", "--name-only", commit] + ([folder] if folder else [])
paths = [p for p in git(*ls).decode().split("\0") if p and not SKIP.search(p)]
if not paths:
    sys.exit(f"ERROR no files in {commit} under {folder or 'the repository'}: check the folder")
tests = [p for p in paths if TEST.search(p)]
code = [p for p in paths if CODE.search(p) and not TEST.search(p) and not p.endswith(".d.ts")]
test_dirs = {os.path.dirname(p) for p in tests}
data = [p for p in paths if DATA.search(p) and (os.path.dirname(p) in test_dirs or TEST_PLACE.search(p))]

text = {p: b.decode("utf-8", "replace").replace("\r\n", "\n") for p, b in read_blobs(tests + code).items()}
data_blobs = read_blobs(data)
known = set(paths)
aliased = [p for p, s in text.items() if ALIAS.search(s)]
if aliased:
    warn(f"{len(aliased)} files import by an alias, not followed: shared_helpers and code_files may be wrong")


def resolve(src, rel):
    base = os.path.normpath(os.path.join(os.path.dirname(src), rel))
    for cand in (
        [base]
        + [base + e for e in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs")]
        + [base + "/index" + e for e in (".ts", ".tsx", ".js", ".jsx")]
    ):
        if cand in known:
            return cand
    return None


importers = defaultdict(set)
for p in tests + code:
    for rel in IMPORT.findall(text.get(p, "")):
        target = resolve(p, rel)
        if target:
            importers[target].add(p)
test_set = set(tests)
helper_set = set()
while True:  # a helper: imported only by tests and by other helpers
    more = {p for p in code if p not in helper_set and importers[p] and importers[p] <= test_set | helper_set}
    if not more:
        break
    helper_set |= more
helpers = sorted(helper_set)
app_code = [p for p in code if p not in helper_set]


def own_test(p):
    stem = CODE.sub("", p)
    d, b = os.path.split(stem)
    for kind in ("test", "spec"):
        for e in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"):
            if f"{stem}.{kind}{e}" in test_set or os.path.join(d, "__tests__", f"{b}.{kind}{e}") in test_set:
                return True
    return False


blocks, name_styles, bodies = [], Counter(), Counter()
counts = Counter()
fake_time_files = 0
unread = []
for p in tests:
    s = text.get(p, "")
    counts["disabled"] += len(DISABLED.findall(s))
    counts["by_role_text"] += len(BY_ROLE.findall(s))
    counts["by_test_id"] += len(BY_TEST_ID.findall(s))
    counts["by_css"] += len(BY_CSS.findall(s))
    counts["component_internals"] += len(INTERNALS.findall(s))
    counts["real_pauses"] += len(PAUSE.findall(s))
    counts["time_now_calls"] += len(NOW.findall(s))
    fake_time_files += bool(FAKE_TIME.search(s))
    starts = [m.start() for m in BLOCK.finditer(s)]
    if not starts:
        unread.append(p)
    for i, a in enumerate(starts):
        body = s[a : starts[i + 1] if i + 1 < len(starts) else len(s)]
        m = TITLE.search(body[:400])
        name = m.group(2).strip() if m else ""
        checks = [ln for ln in body.splitlines() if CHECK.search(ln)]
        # a query that fails when the element is not there (getByText) is a real check even with toBeTruthy()
        weak = (
            bool(checks)
            and all(WEAK.search(ln) and not BY_ROLE.search(ln) and not BY_TEST_ID.search(ln) for ln in checks)
            or bool(WEAK_NAME.search(name))
        )
        style = (
            "should"
            if name.lower().startswith("should ")
            else "when"
            if re.match(r"(when|given|if) ", name, re.IGNORECASE)
            else "arrow"
            if re.search(r"->|→|=>", name)
            else "plain"
        )
        name_styles[style] += 1
        lines = body.strip().count("\n") + 1
        norm = re.sub(r"\s+", "", body[m.end() :] if m else body)
        if lines >= 3:
            bodies[hashlib.sha1(norm.encode()).hexdigest()] += 1
        blocks.append({"file": p, "name": name[:120], "lines": lines, "check": bool(checks), "weak": weak})

data_hashes = Counter(hashlib.sha1(b).hexdigest() for b in data_blobs.values())
n = len(blocks)
if unread:
    warn(f"{len(unread)} test files without a test block read, see BLOCK: {', '.join(unread[:3])}")
if not tests:
    warn(f"no test files found in {commit}: check the commit, the folder and TEST")
out = {
    "commit": commit,
    "folder": folder or ".",
    "test_files": len(tests),
    "test_blocks": n,
    "no_check": sum(not b["check"] for b in blocks),
    "weak_only": sum(b["weak"] and b["check"] for b in blocks),
    "disabled": counts["disabled"],
    "name_styles": dict(name_styles),
    "name_dominant_share": round(max(name_styles.values()) / n, 2) if n else 0,
    "dup_test_bodies": sum(c - 1 for c in bodies.values() if c > 1),
    "test_data_files": len(data),
    "dup_data_copies": sum(c - 1 for c in data_hashes.values() if c > 1),
    "code_files": len(app_code),
    "code_with_own_test": sum(own_test(p) for p in app_code),
    "test_next_to_code": sum(1 for p in tests if "/__tests__/" not in p),
    "shared_helpers": len(helpers),
    "by_role_text": counts["by_role_text"],
    "by_test_id": counts["by_test_id"],
    "by_css": counts["by_css"],
    "component_internals": counts["component_internals"],
    "real_pauses": counts["real_pauses"],
    "fake_time_files": fake_time_files,
    "time_now_calls": counts["time_now_calls"],
}
if dump:
    report = {"metrics": out, "helpers": helpers, "blocks": blocks}
    Path(dump).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False))
