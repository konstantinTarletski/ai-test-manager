#!/usr/bin/env python3
# file version 2.2.0-dev.1
"""Static test metrics of one commit, read straight from git objects (no checkout).

Usage: testmetrics.py <repo> <commit> [--dump <file>]

WARNING in stderr - the numbers miss something: fix the patterns below for this project and run again.
"""

import argparse
import hashlib
import json
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("repo")
parser.add_argument("commit")
parser.add_argument("--dump")
options = parser.parse_args()
repo, commit, dump = options.repo, options.commit, options.dump

TEST_DIR = re.compile(r"(^|/)src/(test|integrationTest|testFixtures)/")
SUPPORT_MAIN = re.compile(r"^modules-etc/test[^/]*/src/main/")
EXCLUDE = re.compile(r"^(etc/|.*/performance-test/)")
OTHER_LANGUAGE = re.compile(r"\.(kt|groovy|scala)$")


def warn(message):
    print("WARNING", message, file=sys.stderr)


def git(*args):
    done = subprocess.run(["git", "-C", repo, *args], capture_output=True, check=False)
    if done.returncode:
        sys.exit(f"ERROR git {' '.join(args)}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout


paths = git("ls-tree", "-r", "-z", "--name-only", commit).decode().split("\0")
paths = [p for p in paths if p and not EXCLUDE.match(p)]
test_java = [p for p in paths if p.endswith(".java") and (TEST_DIR.search(p) or SUPPORT_MAIN.match(p))]
test_res = [p for p in paths if not p.endswith(".java") and TEST_DIR.search(p) and "/resources/" in p]
main_java = [p for p in paths if p.endswith(".java") and "/src/main/java/" in f"/{p}" and not SUPPORT_MAIN.match(p)]
other_language = [p for p in paths if OTHER_LANGUAGE.search(p) and TEST_DIR.search(p)]
if other_language:
    warn(f"{len(other_language)} test files are not Java, they are not counted: {', '.join(other_language[:3])}")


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


src = {p: b.decode("utf-8", "replace").replace("\r\n", "\n") for p, b in read_blobs(test_java).items()}
res_blobs = read_blobs(test_res)

TEST_ANN = re.compile(r"@(Test|ParameterizedTest|RepeatedTest|TestFactory|TestTemplate)\b")
METHOD_SIG = re.compile(
    r"(?:public|protected|private|static|final|synchronized|\s)*[\w<>\[\],.?$ ]+\s+([\w$]+)\s*\([^;{]*\)\s*(?:throws [\w.,\s]+)?\{",
    re.DOTALL,
)
CHECK = re.compile(
    r"\bassert\w*\s*\(|\bassertThat\b|\bverify\w*\s*\(|\bexpect\w*\s*\(|andExpect|\.then\(\)|statusCode\(|"
    r"isEqualTo|containsExactly|\bfail\s*\(|StepVerifier|JSONAssert|assertJson|\bcheck[A-Z]\w*\s*\(|"
    r"hasSize|isTrue|isFalse|isEmpty|isNull|isNotNull|extracting|satisfies|\.body\(|jsonPath|"
    r"\bthen\s*\(|should\w*\s*\(|matches\s*\("
)
WEAK_LINE = re.compile(
    r"assertNotNull|isNotNull\(\)|isNotEmpty\(\)|notNullValue|status\(\)\.isOk\(\)|statusCode\((200|HttpStatus\.OK"
    r"(\.value\(\))?)\)|HttpStatus\.OK\b|isPresent\(\)|is2xxSuccessful|assertDoesNotThrow|assertTrue\(\s*\w+\s*!=\s*null"
)
TIME = re.compile(
    r"\b(LocalDate|LocalDateTime|Instant|ZonedDateTime|OffsetDateTime|LocalTime|YearMonth|Year)\.now\(\s*\)|new Date\(\)|"
    r"System\.currentTimeMillis\(\)|Calendar\.getInstance\(\)"
)
SLEEP = re.compile(r"Thread\.sleep\(|TimeUnit\.\w+\.sleep\(")
DISABLED = re.compile(r"@(Disabled|Ignore)\b")
COMMENT_LINE = re.compile(r"^([ \t]*//)(.*)$", re.MULTILINE)
COMMENTED_TEST = re.compile(r"^\s*//\s*@Test", re.MULTILINE)
MOCK_FIELD = re.compile(r"@Mock\b|@MockBean\b|@MockitoBean\b|@SpyBean\b|@MockitoSpyBean\b|\bmock\(|\bspy\(")
SPRING_MOCK = re.compile(r"@MockBean\b|@MockitoBean\b|@SpyBean\b|@MockitoSpyBean\b")
WHEN = re.compile(r"\bwhen\(|\bgiven\(|doReturn\(|doThrow\(")


def body_from(text, start):
    depth, i, n = 0, start, len(text)
    while i < n:
        c = text[i]
        if c == '"':
            if text.startswith('"""', i):
                j = text.find('"""', i + 3)
                i = n if j < 0 else j + 3
                continue
            i += 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        elif c == "'":
            i += 1
            while i < n and text[i] != "'":
                i += 2 if text[i] == "\\" else 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        elif text.startswith("/*", i):
            j = text.find("*/", i)
            i = n if j < 0 else j + 2
            continue
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1 : i]
        i += 1
    return text[start + 1 :]


def methods(text):
    """(name, annotations_text, body) of every method in the file."""
    out = []
    # the words of comments are not code: the same length, so that the places in the text stay
    code_only = COMMENT_LINE.sub(lambda c: c[1] + "/" * len(c[2]), text)
    for m in METHOD_SIG.finditer(code_only):
        name = m.group(1)
        if name in ("if", "for", "while", "switch", "catch", "synchronized", "return", "new", "else"):
            continue
        brace = m.end() - 1
        pre_lines = code_only[max(0, m.start() - 8000) : m.start()].split("\n")
        keep, depth = [], 0  # depth - inside the brackets of an annotation of several lines, @CsvSource({ ... })
        for l in reversed(pre_lines[:-1] if pre_lines and not pre_lines[-1].strip() else pre_lines):
            s = l.strip()
            if s.startswith("//"):
                continue  # a comment between @Test and the method; a commented @Test is not a test
            if not depth and s.endswith((";", "}", "{", "*/")):
                break
            code = re.sub(r'"(?:\\.|[^"\\])*"', "", s)
            depth = max(0, depth + code.count(")") - code.count("("))
            keep.append(l)
        ann = "\n".join(reversed(keep))
        out.append((name, ann + text[m.start() : m.end()], body_from(text, brace)))
    return out


def lines(s):
    return [l for l in s.split("\n") if l.strip() and l.strip() not in ("{", "}", "});", ");")]


def is_integration(path, text):
    name = path.rsplit("/", 1)[-1]
    return (
        "/integrationTest/" in path
        or re.search(r"(IT|ITest|IntegrationTest|MockIT)\.java$", name) is not None
        or "@SpringBootTest" in text
        or re.search(r"(^|/)(tests|app)/src/test/", path) is not None
        or re.search(r"extends\s+\w*(IntegrationTest|ITest|IT)\w*", text) is not None
    )


# helper methods that check something, across all test sources
helper_checks = set()
parsed = {}
for p, t in src.items():
    ms = methods(t)
    parsed[p] = ms
    for name, ann, body in ms:
        if not TEST_ANN.search(ann) and CHECK.search(body):
            helper_checks.add(name)
helper_bodies = [(name, body) for ms in parsed.values() for name, ann, body in ms if not TEST_ANN.search(ann)]
while True:  # a helper that calls a checking helper checks too
    hre = (
        re.compile(r"\b(" + "|".join(map(re.escape, sorted(helper_checks, key=len, reverse=True))) + r")\s*\(")
        if helper_checks
        else None
    )
    added = {n for n, b in helper_bodies if n not in helper_checks and hre and hre.search(b)}
    if not added:
        break
    helper_checks |= added
helper_re = (
    re.compile(r"\b(" + "|".join(map(re.escape, sorted(helper_checks, key=len, reverse=True))) + r")\s*\(")
    if helper_checks
    else None
)

main_by_name = defaultdict(list)
for p in main_java:
    main_by_name[p.rsplit("/", 1)[-1][:-5]].append(f"/{p}".split("/src/main/java/", 1)[1].rpartition("/")[0])

tm = []
files = {"test_classes": 0, "support": 0, "abstract_bases": 0, "loc": 0}
unread = []
name_styles = Counter()
pkg = {"found": 0, "same": 0}
spring_mocks_it = 0
it_files = 0
unit_when, unit_verify, unit_n = [], 0, 0
disabled = commented = time_calls = sleeps = 0
body_hashes = Counter()
for p, t in src.items():
    files["loc"] += len(lines(t))
    ms = parsed[p]
    tests = [(n, a, b) for n, a, b in ms if TEST_ANN.search(a)]
    disabled += len(DISABLED.findall(t))
    commented += len(COMMENTED_TEST.findall(t))
    time_calls += len(TIME.findall(t))
    sleeps += len(SLEEP.findall(t))
    if re.search(r"\babstract\s+class\b", t):
        files["abstract_bases"] += 1
    marked = len(re.findall(rf"^[ \t]*{TEST_ANN.pattern}", t, re.MULTILINE))
    if marked > len(tests):
        unread.append(f"{p} ({marked - len(tests)})")
    if not tests:
        files["support"] += 1
        continue
    files["test_classes"] += 1
    integ = is_integration(p, t)
    if integ:
        it_files += 1
        spring_mocks_it += len(SPRING_MOCK.findall(t))
    cls = p.rsplit("/", 1)[-1][:-5]
    base = re.sub(r"(MockIT|IntegrationTest|ITest|IT|Tests|Test)$", "", cls)
    m = re.search(r"^package\s+([\w.]+)\s*;", t, re.MULTILINE)
    if base in main_by_name and m:
        pkg["found"] += 1
        if m.group(1).replace(".", "/") in main_by_name[base]:
            pkg["same"] += 1
    for name, ann, body in tests:
        bl = lines(body)
        check_lines = [l for l in bl if CHECK.search(l) or (helper_re and helper_re.search(l))]
        has_check = bool(check_lines) or "expected" in ann or "expectedExceptions" in ann
        weak_only = has_check and all(WEAK_LINE.search(l) for l in check_lines) and not ("expected" in ann)
        first = next((i for i, l in enumerate(bl) if CHECK.search(l) or (helper_re and helper_re.search(l))), len(bl))
        if name.startswith("test"):
            style = "test-prefix"
        elif "_" in name:
            style = "underscore"
        elif re.match(r"(should|given|when)[A-Z]", name):
            style = "should/given"
        else:
            style = "camel"
        name_styles[style] += 1
        norm = re.sub(r"\s+", "", body)
        if len(norm) > 80:
            body_hashes[hashlib.md5(norm.encode()).hexdigest()] += 1
        rec = {
            "file": p,
            "name": name,
            "lines": len(bl),
            "setup": first,
            "check": has_check,
            "weak": weak_only,
            "integ": integ,
            "when": len(WHEN.findall(body)),
            "verify": "verify(" in body,
            "param": "ParameterizedTest" in ann,
        }
        tm.append(rec)
        if not integ:
            unit_n += 1
            unit_when.append(rec["when"])
            unit_verify += rec["verify"]

res_hash = Counter(hashlib.md5(b).hexdigest() for b in res_blobs.values())
dup_res = sum(c - 1 for c in res_hash.values() if c > 1)
dup_bodies = sum(c - 1 for c in body_hashes.values() if c > 1)
n = len(tm)
if unread:
    warn(f"tests not read in {len(unread)} files, see METHOD_SIG: {', '.join(unread[:3])}")
if not n:
    warn(f"no tests found in {commit}: check the commit and TEST_DIR")
no_check = [r for r in tm if not r["check"]]
weak = [r for r in tm if r["weak"]]
out = {
    "commit": commit,
    "test_methods": n,
    "unit_methods": unit_n,
    "integ_methods": n - unit_n,
    **files,
    "test_res_files": len(res_blobs),
    "dup_res_copies": dup_res,
    "dup_test_bodies": dup_bodies,
    "no_check": len(no_check),
    "weak_only": len(weak),
    "median_lines": statistics.median(r["lines"] for r in tm) if tm else 0,
    "p90_lines": sorted(r["lines"] for r in tm)[int(0.9 * n)] if tm else 0,
    "median_setup": statistics.median(r["setup"] for r in tm) if tm else 0,
    "unit_median_when": statistics.median(unit_when) if unit_when else 0,
    "unit_verify_share": round(unit_verify / unit_n, 2) if unit_n else 0,
    "it_files": it_files,
    "spring_mocks_in_it": spring_mocks_it,
    "disabled": disabled,
    "commented_tests": commented,
    "time_now_calls": time_calls,
    "sleeps": sleeps,
    "name_styles": dict(name_styles),
    "name_dominant_share": round(max(name_styles.values()) / n, 2) if n else 0,
    "pkg_found": pkg["found"],
    "pkg_same_share": round(pkg["same"] / pkg["found"], 2) if pkg["found"] else 0,
}
print(json.dumps(out, ensure_ascii=False))
if dump:
    with open(dump, "w", encoding="utf-8") as f:
        json.dump({"summary": out, "no_check": no_check, "weak": weak, "methods": tm}, f, ensure_ascii=False)
