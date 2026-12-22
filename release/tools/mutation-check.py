#!/usr/bin/env python3
# file version 2.0-dev.11
"""Do the tests catch small errors? Put one error at a time into the code, run a test suite, count new failures.

Usage:
  python3 mutation-check.py <config.json> <repo-dir> <suite> [<id>,<id>...] [--no-baseline] [--env=<name>]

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

An item is caught when at least one test fails that did not fail in the baseline.
The run of an item is limited: "timeout" of the suite (seconds), by default 3 times the baseline run, at least 60 s.
The time is up -> the run is stopped with its child processes and the item is caught (timed out, as in PIT).
Results: <repo-dir>-<suite>-results.json, printed line by line as well.
"""
import glob
import json
import os
import signal
import subprocess
import sys
import time
import xml.etree.ElementTree as ET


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
        report = json.load(open(path))
    except ValueError:
        return []
    if not isinstance(report, dict) or not isinstance(report.get("testResults"), list):
        return []
    tests = []
    for file in report["testResults"]:
        name = os.path.relpath(file.get("name", ""), repo)
        cases = file.get("assertionResults") or []
        if not cases and file.get("status") == "failed":
            tests.append((name + "#the file does not run", True))
        for case in cases:
            tests.append((name + "#" + case.get("fullName", ""), case.get("status") == "failed"))
    return tests


def run(repo, suite, env, limit=None):
    """Runs the suite; limit - seconds, then the run with its child processes is stopped. Returns
    (seconds, compiled, output, timed out)."""
    if suite.get("clean", False):
        for pattern in suite["results"]:
            for d in glob.glob(os.path.join(repo, pattern), recursive=True):
                subprocess.run(["rm", "-rf", d])
    start = time.time()
    p = subprocess.Popen(suite["command"], cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         text=True, start_new_session=True)
    try:
        out, err = p.communicate(timeout=limit)
        timed_out = False
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        out, err = p.communicate()
        timed_out = True
    text = out + err
    compiled = not any(s in text for s in ("Compilation failed", "compileJava FAILED", "compileTestJava FAILED"))
    return round(time.time() - start), compiled, text, timed_out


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
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    config = json.load(open(args[0]))
    repo, suite_name = os.path.abspath(args[1]), args[2]
    ids = args[3].split(",") if len(args) > 3 else None
    suite = config["suites"][suite_name]
    env = dict(os.environ)
    env_name = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--env=")), None)
    for k, v in config.get("env", {}).get(env_name, {}).items() if env_name else config.get("env", {}).items():
        env[k] = os.path.expanduser(v)
    out_file = f"{repo}-{suite_name}-results.json"
    base_file = f"{repo}-{suite_name}-baseline.txt"
    results = json.load(open(out_file)) if os.path.exists(out_file) else {}

    if "--no-baseline" in sys.argv and os.path.exists(base_file):
        base = set(open(base_file).read().split())
    else:
        secs, compiled, text, _ = run(repo, suite, env)
        base, total = failing(repo, suite)
        open(base_file, "w").write("\n".join(sorted(base)))
        results["baseline"] = {"tests": total, "failing": len(base), "secs": secs, "compiled": compiled}
        print("baseline", results["baseline"], flush=True)
        if not compiled or baseline_stop(results["baseline"]):
            print(text[-3000:])
    if not results.get("baseline", {}).get("compiled", True):
        sys.exit(1)
    stop = baseline_stop(results.get("baseline"))
    if stop:
        print("stop:", stop, flush=True)
        sys.exit(1)
    base_secs = results.get("baseline", {}).get("secs")
    limit = suite.get("timeout") or (max(60, 3 * base_secs) if base_secs else None)
    print("time limit of an item:", f"{limit}s" if limit else "none (no saved baseline time)", flush=True)

    for item in config["items"]:
        if ids and item["id"] not in ids:
            continue
        path = os.path.join(repo, item["file"])
        original = open(path).read()
        if original.count(item["from"]) < 1:
            results[item["id"]] = {"what": item["what"], "error": "text not found"}
            print(item["id"], "text not found", flush=True)
            continue
        open(path, "w").write(original.replace(item["from"], item["to"], 1))
        try:
            secs, compiled, text, timed_out = run(repo, suite, env, limit)
        finally:
            open(path, "w").write(original)
        if timed_out:
            results[item["id"]] = {"what": item["what"], "caught": True, "timeout": limit, "secs": secs}
            print(item["id"], "caught", f"timeout {limit}s", flush=True)
            json.dump(results, open(out_file, "w"), indent=1)
            continue
        now, total = failing(repo, suite)
        new = sorted(now - base)
        results[item["id"]] = {"what": item["what"], "caught": len(new) > 0, "failed": len(new), "tests": total,
                               "compiled": compiled, "secs": secs, "by": new[:5]}
        print(item["id"], "caught" if new else "NOT caught", len(new), total, f"{secs}s",
              "" if compiled else "COMPILE ERROR", new[:2], flush=True)
        json.dump(results, open(out_file, "w"), indent=1)
    json.dump(results, open(out_file, "w"), indent=1)
    print("done")


if __name__ == "__main__":
    main()
