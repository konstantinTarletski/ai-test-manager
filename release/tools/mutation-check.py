#!/usr/bin/env python3
# file version 2.2.0-dev.1
"""Do the tests catch small errors? Put one error at a time into the code, run a test suite, count new failures.

Usage:
  python3 mutation-check.py <config.json> <repo-dir> <suite> [<id>,<id>...] [--no-baseline] [--env=<name>]
      [--from=<working copy>] [--minutes=<n>]

- config.json: the suites (test commands and the folders of their results: JUnit XML files or the Jest report of
  `jest --json --outputFile=<folder>/<file>.json`) and the items: errors put into the code
  and reverted fixes of past bugs. Each item: id, file (from the repo root), from (exact text in the file),
  to (what it becomes), what (one line).
- repo-dir: a scratch clone at the commit to check (git clone --shared <repo> <dir>; git -C <dir> checkout <commit>).
  The script changes one file at a time and restores it after the run; never point it at a working copy.
- suite: a key of "suites" in the config (for example unit or it).
- A baseline run first: tests that already fail are not counted. --no-baseline reuses the saved one.
  The baseline finds no tests or all of them fail -> it stops: nothing to measure, fix the run first.
- env: environment variables for the build (JAVA_HOME); when the two commits need different ones,
  "env" holds named sets and --env=<name> picks one.
- from: the check after a plan, its tests are not committed yet. The clone is put on the commit of the working copy and
  gets its changes: changed, new and deleted files. The working copy is only read; one clone is enough for all plans.
- minutes: about how long the whole check may take; a quarter more is fine. The next item would not fit even so - it
  is not run, the ids are printed.

An item is caught when at least one test fails that did not fail in the baseline.
An item with no answer is NOT MEASURED, never "not caught": the code does not build, the run gave no new results, the
text is not in the file. The exit code is then 1: fix the item (or the config, or this script) and run it again.
The run of an item is limited: "timeout" of the suite (seconds), by default 3 times the baseline run, at least 60 s.
The time is up -> the run is stopped with its child processes and the item is caught (timed out, as in PIT).
Results: <repo-dir>-<suite>-results.json, printed line by line as well.
"""

import argparse
import glob
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

BUILD_FAILED = ("Compilation failed", "compileJava FAILED", "compileTestJava FAILED")  # in the output of the run
NOT_STARTED = "#the file does not run"


def git(repo, *command):
    """The output of a git command as a list of its NUL-separated parts; git fails - the script stops."""
    p = subprocess.run(["git", "-C", repo, *command], capture_output=True, check=False)
    if p.returncode:
        sys.exit(f"ERROR git {' '.join(command)} in {repo}: {p.stderr.decode('utf-8', 'replace').strip()}")
    return [part for part in p.stdout.decode("utf-8", "replace").split("\0") if part.strip()]


def take_changes(source, clone):
    """Puts the clone on the commit of the working copy and copies the changes that are not committed."""
    source = git(source, "rev-parse", "--show-toplevel")[0].strip()
    clone_root = git(clone, "rev-parse", "--show-toplevel")[0].strip()
    if os.path.realpath(source) == os.path.realpath(clone_root):
        sys.exit(f"ERROR {clone} is the working copy itself, a clone is needed: git clone --shared {source} <dir>")
    copied = Path(f"{clone_root}-copied.txt")  # the new files of the last time: not in git, checkout leaves them
    for name in copied.read_text(encoding="utf-8").splitlines() if copied.is_file() else []:
        Path(clone_root, name).unlink(missing_ok=True)
    git(clone, "checkout", "--quiet", "--force", "--detach", git(source, "rev-parse", "HEAD")[0].strip())
    changed = []
    # --ignore-cr-at-eol: a Windows checkout read from WSL shows every file as changed, only the line ends differ
    for line in git(source, "diff", "HEAD", "--numstat", "-z", "--no-renames", "--ignore-cr-at-eol"):
        plus, minus, name = line.split("\t", 2)
        if (plus, minus) != ("0", "0"):
            changed.append(name)
    added = git(source, "ls-files", "--others", "--exclude-standard", "-z")
    copied.write_text("\n".join(added), encoding="utf-8")
    changed += added
    for name in changed:
        old, new = Path(source, name), Path(clone_root, name)
        if old.is_file():
            new.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(old, new)
        elif new.is_file():
            new.unlink()
    print(f"changes of the working copy: {len(changed)} files", flush=True)


def result_files(repo, suite):
    """The result files as they are now: file -> (time, size); the same before and after a run - it wrote nothing."""
    found = {}
    for pattern in suite["results"]:
        for kind in ("*.xml", "*.json"):
            for f in glob.glob(os.path.join(repo, pattern, kind), recursive=True):
                found[f] = (os.stat(f).st_mtime_ns, os.stat(f).st_size)
    return found


def failing(repo, suite):
    out, total = set(), 0
    for pattern in suite["results"]:
        for f in glob.glob(os.path.join(repo, pattern, "*.xml"), recursive=True):
            for tc in ET.parse(f).getroot().iter("testcase"):
                total += 1
                if tc.find("failure") is not None or tc.find("error") is not None:
                    out.add(tc.get("classname") + "#" + tc.get("name"))
        for f in glob.glob(os.path.join(repo, pattern, "*.json"), recursive=True):
            for name, failed in jest_tests(f, repo):
                total += 1
                if failed:
                    out.add(name)
    return out, total


def jest_tests(path, repo):
    """The tests of a Jest report (jest --json): (file#test, failed); a test file that did not start - one failed test.
    Any other JSON file in the folder is skipped."""
    try:
        report = json.loads(Path(path).read_text(encoding="utf-8"))
    except ValueError:
        return []
    if not isinstance(report, dict) or not isinstance(report.get("testResults"), list):
        return []
    tests = []
    for file in report["testResults"]:
        name = os.path.relpath(file.get("name", ""), repo)
        cases = file.get("assertionResults") or []
        if not cases and file.get("status") == "failed":
            tests.append((name + NOT_STARTED, True))
        for case in cases:
            tests.append((name + "#" + case.get("fullName", ""), case.get("status") == "failed"))
    return tests


def run(repo, suite, env, limit=None):
    """Runs the suite; limit - seconds, then the run with its child processes is stopped. Returns
    (seconds, compiled, output, timed out, exit code)."""
    if suite.get("clean", False):
        for pattern in suite["results"]:
            for d in glob.glob(os.path.join(repo, pattern), recursive=True):
                subprocess.run(["rm", "-rf", d], check=False)
    start = time.time()
    p = subprocess.Popen(
        suite["command"],
        cwd=repo,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    try:
        out, err = p.communicate(timeout=limit)
        timed_out = False
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        out, err = p.communicate()
        timed_out = True
    text = out + err
    compiled = not any(s in text for s in BUILD_FAILED)
    return round(time.time() - start), compiled, text, timed_out, p.returncode


def not_measured(compiled, fresh, new, code, base_code):
    """Why the run of an item says nothing about the tests, or None."""
    if not compiled:
        return "the code does not build with this error"
    if not fresh:
        return f"the run wrote no new test results (exit code {code}) - does the code build with this error?"
    if not new and base_code is not None and code != base_code:
        return f"no test failed, but the exit code is {code}, in the baseline {base_code} - did all tests run?"
    if new and all(name.endswith(NOT_STARTED) for name in new):
        return "the test files did not start - does the code build with this error?"
    return None


def baseline_stop(baseline):
    """Why the items cannot be measured on this baseline, or None."""
    if not baseline:
        return None
    if not baseline.get("tests"):
        return "no test results - did the suite run? check the command and the results folders of the suite"
    if baseline.get("failing") == baseline["tests"]:
        return f"all {baseline['tests']} tests fail before any error - nothing to measure; fix the run first"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("config")
    parser.add_argument("repo")
    parser.add_argument("suite")
    parser.add_argument("ids", nargs="?")
    parser.add_argument("--no-baseline", action="store_true")
    parser.add_argument("--env")
    parser.add_argument("--from", dest="source")
    parser.add_argument("--minutes", type=float)
    options = parser.parse_args()
    started = time.time()
    config = json.loads(Path(options.config).read_text(encoding="utf-8"))
    repo, suite_name = os.path.abspath(options.repo), options.suite
    ids = options.ids.split(",") if options.ids else [item["id"] for item in config["items"]]
    if suite_name not in config["suites"]:
        sys.exit(f"ERROR no suite {suite_name} in the config; suites: {', '.join(config['suites'])}")
    unknown = sorted(set(ids) - {item["id"] for item in config["items"]})
    if unknown or not ids:
        sys.exit(f"ERROR no such items in the config: {', '.join(unknown) or 'the list is empty'}")
    suite = config["suites"][suite_name]
    env = dict(os.environ)
    env_name = options.env
    if env_name and env_name not in config.get("env", {}):
        sys.exit(f"ERROR no env {env_name} in the config")
    for k, v in config.get("env", {}).get(env_name, {}).items() if env_name else config.get("env", {}).items():
        env[k] = os.path.expanduser(v)
    out_file = f"{repo}-{suite_name}-results.json"
    base_file = f"{repo}-{suite_name}-baseline.txt"
    results = json.loads(Path(out_file).read_text(encoding="utf-8")) if os.path.exists(out_file) else {}
    if options.source:
        take_changes(options.source, repo)

    if options.no_baseline and os.path.exists(base_file):
        base = set(Path(base_file).read_text(encoding="utf-8").splitlines())
    else:
        before = result_files(repo, suite)
        secs, compiled, text, _, code = run(repo, suite, env)
        base, total = failing(repo, suite)
        if before and result_files(repo, suite) == before:
            total = 0  # only results of an earlier run are there
        Path(base_file).write_text("\n".join(sorted(base)), encoding="utf-8")
        results["baseline"] = {"tests": total, "failing": len(base), "secs": secs, "compiled": compiled, "code": code}
        print("baseline", results["baseline"], flush=True)
        if not compiled or baseline_stop(results["baseline"]):
            print(text[-3000:])
    if not results.get("baseline", {}).get("compiled", True):
        sys.exit(1)
    stop = baseline_stop(results.get("baseline"))
    if stop:
        print("stop:", stop, flush=True)
        sys.exit(1)
    if base:
        print("WARNING", f"{len(base)} tests fail before any error, they catch nothing:", sorted(base)[:5], flush=True)
    base_secs, base_code = (results.get("baseline", {}).get(key) for key in ("secs", "code"))
    limit = suite.get("timeout") or (max(60, 3 * base_secs) if base_secs else None)
    print("time limit of an item:", f"{limit}s" if limit else "none (no saved baseline time)", flush=True)

    def save(item, result):
        results[item["id"]] = {"what": item["what"], **result}
        Path(out_file).write_text(json.dumps(results, indent=1), encoding="utf-8")
        if "error" in result:
            print(item["id"], "NOT MEASURED:", result["error"], flush=True)

    items = [item for item in config["items"] if item["id"] in ids]
    longest = base_secs or 0
    for k, item in enumerate(items):
        if options.minutes and time.time() - started + longest > options.minutes * 60 * 1.25:
            print("time is up, not run:", ", ".join(left["id"] for left in items[k:]), flush=True)
            items = items[:k]
            break
        path = Path(repo, item["file"])
        if not path.is_file():
            save(item, {"error": f"no file {item['file']}"})
            continue
        original = path.read_bytes()
        code_text = original.decode("utf-8").replace("\r\n", "\n")
        found = code_text.count(item["from"])
        if not found or item["from"] == item["to"]:
            save(item, {"error": "text not found" if not found else "from and to are the same"})
            continue
        if found > 1:
            print("WARNING", item["id"], f"the text is in the file {found} times, the first one is changed", flush=True)
        before = result_files(repo, suite)
        path.write_text(code_text.replace(item["from"], item["to"], 1), encoding="utf-8")
        try:
            secs, compiled, text, timed_out, code = run(repo, suite, env, limit)
        finally:
            path.write_bytes(original)
        longest = max(longest, secs)
        if timed_out:
            save(item, {"caught": True, "timeout": limit, "secs": secs})
            print(item["id"], "caught", f"timeout {limit}s", flush=True)
            continue
        now, total = failing(repo, suite)
        new = sorted(now - base)
        error = not_measured(compiled, result_files(repo, suite) != before, new, code, base_code)
        if error:
            save(item, {"error": error, "secs": secs, "output": text[-1500:]})
            continue
        save(item, {"caught": len(new) > 0, "failed": len(new), "tests": total, "secs": secs, "by": new[:5]})
        print(item["id"], "caught" if new else "NOT caught", len(new), total, f"{secs}s", new[:2], flush=True)
    errors = [item["id"] for item in items if "error" in results[item["id"]]]
    caught = sum(results[item["id"]].get("caught", False) for item in items)
    print(f"done: caught {caught} of {len(items) - len(errors)} measured")
    if errors:
        sys.exit(f"ERROR not measured: {', '.join(errors)} - fix them and run again, the reasons are above")


if __name__ == "__main__":
    main()
