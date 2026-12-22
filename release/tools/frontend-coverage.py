#!/usr/bin/env python3
# file version 2.0-dev.10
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
"""
import json
import os
import re
import sys


def matcher(patterns):
    compiled = [re.compile(p) for p in patterns]
    return lambda name: any(p.search(name) for p in compiled)


def percent(covered, total):
    return f'{100 * covered / total:.1f}% ({covered} of {total} lines)' if total else '-'


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        sys.exit(__doc__)
    config = json.load(open(args[0], encoding='utf8'))
    summary = json.load(open(args[1], encoding='utf8'))
    show_files = '--files' in sys.argv

    src = config.get('src', 'src/app/')
    norm = config.get('norm', 80)
    wiring = matcher(config.get('wiring', []))
    component = matcher([config.get('components', r'\.component\.ts$')])
    plain = matcher(config.get('plain', []))
    key_given = config.get('key')
    key_part = matcher(key_given) if key_given else (lambda name: True)
    not_key = matcher(config.get('not_key', []))
    test_suffix = config.get('test', '.spec.ts')

    files, root = {}, None
    for path, numbers in summary.items():
        marker = '/' + src
        if path == 'total' or marker not in path:
            continue
        name = path.split(marker, 1)[1]
        files[name] = (numbers['lines']['covered'], numbers['lines']['total'])
        root = root or path.split(marker, 1)[0] + marker
    if not files:
        sys.exit(f'no files under "{src}" in {args[1]}')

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
        stem = re.sub(r'\.[cm]?[jt]sx?$', '', name)
        folder, base = os.path.split(stem)
        tests = (stem + test_suffix, os.path.join(folder, '__tests__', base + test_suffix))
        return any(os.path.exists(root + t) for t in tests)

    own_test = [n for n in with_logic if has_own_test(n)]
    in_screen = [n for n in with_logic if n not in own_test and at_norm(n)]
    low = sorted((files[n][0] / files[n][1], n) for n in key if not at_norm(n))

    print('overall:', total(files))
    print('logic:', total(logic))
    print('key parts:', total(key))
    print(f'key part files at {norm}% or more: {len(key) - len(low)} of {len(key)}')
    print(f'components with logic that have a test: {len(own_test) + len(in_screen)} of {len(with_logic)} '
          f'({len(own_test)} - their own, {len(in_screen)} - in the test of their screen)')
    if show_files:
        for share, name in low:
            print(f'  {100 * share:5.1f}% {files[name][1]:5d} {name}')


main()
