#!/usr/bin/env python3
# file version 2.2.0-dev.1
"""Coverage numbers of the frontend tests: overall, logic, key parts, components with logic that have a test.

Usage:
  python3 -I frontend-coverage.py <config.json> <coverage-summary.json> [--files]

- coverage-summary.json: the Istanbul summary report of the test runner (Vitest, Jest, Karma: reporter
  json-summary), made by the full run with coverage.
- config.json: which files are what in this project (tools/frontend-coverage/<repo>.json):
    src         the source folder inside the report paths, files are counted from it; default "src/app/"
    norm        the norm of a key part file, %: RULES[frontend] -> 1. Coverage -> 1.3; default 80
    wiring      regular expressions: files that are not code - modules, routes, constants, enums, interfaces
    components  regular expression of a component file; default "\\.component\\.ts$"
    plain       regular expressions: components that only show data, without conditions and actions
    key         regular expressions: files of the key parts (critical and major in KEY-PARTS); default - all code
    not_key     regular expressions: code that is not a key part (minor parts, files without a part)
    test        the suffix of a test file, the file's own extension replaced by it ("x.component.ts" ->
                "x.component.spec.ts", "Form.jsx" -> "Form.test.jsx" with ".test.jsx"); the test file is next to
                its file or in the folder "__tests__" beside it; default ".spec.ts"
  A file name is its path from "src"; a regular expression matches any part of it.
- --files: the key part files below the norm, the lowest first.

Prints:
  overall    all files under "src"
  logic      code without wiring and components
  key parts  code of the key parts
  key part files at the norm or more
  components with logic that have a test: their own test file, or covered to the norm by the tests of their screen
WARNING in stderr - the numbers miss something: fix the config or this script and run again.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

CONFIG_KEYS = {"src", "norm", "wiring", "components", "plain", "key", "not_key", "test"}


def warn(message):
    print("WARNING", message, file=sys.stderr)


def matcher(patterns):
    compiled = [re.compile(p) for p in ([patterns] if isinstance(patterns, str) else patterns)]
    return lambda name: any(p.search(name) for p in compiled)


def percent(covered, total):
    return f"{100 * covered / total:.1f}% ({covered} of {total} lines)" if total else "-"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("config")
    parser.add_argument("summary")
    parser.add_argument("--files", action="store_true")
    options = parser.parse_args()
    config = json.loads(Path(options.config).read_text(encoding="utf8"))
    summary = json.loads(Path(options.summary).read_text(encoding="utf8"))
    unknown = sorted(set(config) - CONFIG_KEYS)
    if unknown:
        warn(f"unknown keys of the config, not used: {', '.join(unknown)}; known: {', '.join(sorted(CONFIG_KEYS))}")

    src = config.get("src", "src/app/")
    norm = config.get("norm", 80)
    wiring = matcher(config.get("wiring", []))
    component = matcher([config.get("components", r"\.component\.ts$")])
    plain = matcher(config.get("plain", []))
    key_given = config.get("key")
    key_part = matcher(key_given) if key_given else (lambda name: True)
    not_key = matcher(config.get("not_key", []))
    test_suffix = config.get("test", ".spec.ts")

    files, root, outside = {}, None, []
    for path, numbers in summary.items():
        marker = "/" + src
        if path == "total":
            continue
        path = path.replace("\\", "/")  # a report made on Windows
        if marker not in path:
            outside.append(path)
            continue
        name = path.split(marker, 1)[1]
        files[name] = (numbers["lines"]["covered"], numbers["lines"]["total"])
        root = root or path.split(marker, 1)[0] + marker
    if not files:
        sys.exit(f'ERROR no files under "{src}" in {options.summary}')
    if not os.path.isdir(root):
        warn(f"no folder {root} here (the report is from another machine?) - own test files are not found")
    for key in ("wiring", "components", "plain", "key", "not_key"):
        given = config.get(key, [])
        for pattern in [given] if isinstance(given, str) else given:
            if not any(re.search(pattern, name) for name in files):
                warn(f'"{key}" of the config: no file matches {pattern}')

    def total(names):
        return percent(sum(files[n][0] for n in names), sum(files[n][1] for n in names))

    def at_norm(name):
        return 100 * files[name][0] >= norm * files[name][1]

    code = [n for n in files if not wiring(n)]
    components = [n for n in code if component(n)]
    logic = [n for n in code if n not in components]
    key = [n for n in code if key_part(n) and not not_key(n) and files[n][1]]
    with_logic = [n for n in components if not plain(n)]

    def has_own_test(name):
        stem = re.sub(r"\.[cm]?[jt]sx?$", "", name)
        folder, base = os.path.split(stem)
        tests = (stem + test_suffix, os.path.join(folder, "__tests__", base + test_suffix))
        return any(os.path.exists(root + t) for t in tests)

    own_test = [n for n in with_logic if has_own_test(n)]
    in_screen = [n for n in with_logic if n not in own_test and at_norm(n)]
    low = sorted((files[n][0] / files[n][1], n) for n in key if not at_norm(n))

    print("overall:", total(files))
    print("logic:", total(logic))
    print("key parts:", total(key))
    print(f"key part files at {norm}% or more: {len(key) - len(low)} of {len(key)}")
    print(
        f"components with logic that have a test: {len(own_test) + len(in_screen)} of {len(with_logic)} "
        f"({len(own_test)} - their own, {len(in_screen)} - in the test of their screen)"
    )
    if outside:
        print(f'not counted: {len(outside)} files outside "{src}", for example {outside[0]}')
    if options.files:
        for share, name in low:
            print(f"  {100 * share:5.1f}% {files[name][1]:5d} {name}")


main()
