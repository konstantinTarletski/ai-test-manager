#!/usr/bin/env python3
"""ai-build: the kit is written as Russian Jinja2 templates (src/), compiled into Russian Markdown (build/)
and translated into English (release/).

src/      templates *.md.j2, plain *.md and vars.toml - the only place to edit. A file is a template only when it
          uses variables or blocks, otherwise it is plain .md. A template whose name starts with "_" is
          only extended or included, it is not compiled on its own. Any other file is copied as it is.
build/    compile output, the same tree with .md.j2 -> .md, with source marks (HTML comments) for the reader:
            <!-- BUILD ... -->                          on top: the templates the file is built from
            <!-- FROM src/<file>, блок <name> --> ... <!-- /FROM <name> -->   text of a block of that file
            <!-- FROM vars.toml: <name> -->...<!-- /FROM -->               a value from vars.toml
          Text outside FROM marks comes from the first template of BUILD. Marks never go inside code: a `code`
          span or a fenced code block with parts from elsewhere gets them around it, naming every source.
          A gap - a variable listed in [gaps] of vars.toml - gets another mark, not FROM:
            <!-- SET: <key> -->value<!-- /SET -->     a value the project sets: the tests-install skill puts the
                                                     project's value of <key> between the marks
          FROM is only for the reader of build/, SET is for the install: the two are never mixed. A gap inside
          code stops the build - the mark would show as text there.
release/  English files of build/ without the FROM and BUILD marks, SET marks kept as they are, translated by the
          ai-build skill.
doc/      documentation: doc/ru/ written in Russian, doc/en/ - its English translation, one to one.

Release translates three things, each source into its English file:
  build/<path>  -> release/<path>        doc/ru/<path> -> doc/en/<path>        README.ru.md -> README.md
release/hashes.json - for each source (path from the repository root) the hash of the text, without the marks, its
English file was translated from: a source with another hash is translated again.

A template's kind is the start of its name before the first "-" (src/e2e-test-flow.md.j2 -> e2e), or its first folder
under src/ (src/backend/README.md.j2 -> backend), when vars.toml has [kinds.<kind>]: the template then gets the
variable kind with those values and kind.code = <kind>. Kind files are flat in src/, as a project keeps them in its
docs/: tools/tests-install.py (skill tests-install) copies release/ into a project's docs/, tools/ into its tools/,
puts the project's values into the gaps, and every link still works.

Usage (the repository root is the parent of tools/):
  python3 -I tools/ai-build.py compile
      compile src/ into build/; an undefined variable or a required block left empty stops the build;
      files in build/ without a source are listed, not deleted
  python3 -I tools/ai-build.py strip <build file>
      print the file without the source marks: the text to translate
  python3 -I tools/ai-build.py changed
      sources whose hash differs from release/hashes.json, with their English file: what to translate
  python3 -I tools/ai-build.py mark <source>...
      after translating: record the hash of each given source in release/hashes.json
  python3 -I tools/ai-build.py gaps
      check that every English file has the same SET marks, keys and values, as its build/ file
"""

import hashlib
import json
import re
import shutil
import sys
import tomllib
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, TemplateError, nodes, pass_context

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
BUILD = ROOT / "build"
RELEASE = ROOT / "release"
DOC_RU = ROOT / "doc" / "ru"
DOC_EN = ROOT / "doc" / "en"
README_RU = ROOT / "README.ru.md"
VARS = SRC / "vars.toml"
HASHES = RELEASE / "hashes.json"

# Source marks: blocks of a compiled template go through the filter own, every {{ ... }} through from_var.
BLOCK_OPEN = re.compile(r"\{%(-?)\s*block\s+(\w+)((?:\s+\w+)*?)\s*(-?)%\}")
BLOCK_CLOSE = re.compile(r"\{%(-?)\s*endblock(?:\s+\w+)?\s*(-?)%\}")
VARIABLE = re.compile(r"\{\{(-?)\s*(.+?)\s*(-?)\}\}")
MARK = r"<!-- (?:BUILD|FROM|/FROM)\b(?:(?!-->).)*-->"
MARK_LINE = re.compile(rf"^[ \t]*{MARK}[ \t]*\n", re.M)
MARK_INLINE = re.compile(MARK)

# Variables the build counts itself: name -> where the value comes from (for the FROM mark).
METHOD = SRC / "_test-quality.md.j2"
COMPUTED = {"criteria": "число признаков — строк таблицы в src/_test-quality.md.j2"}


def computed():
    text = METHOD.read_text(encoding="utf-8") if METHOD.exists() else ""
    return {"criteria": len(set(re.findall(r"^\| (\d+) \|", text, re.M)))}


class Loader(FileSystemLoader):
    def get_source(self, environment, template):
        source, filename, uptodate = super().get_source(environment, template)
        source = VARIABLE.sub(lambda m: "{{%s from_var(%s, %r) %s}}" % (m[1], m[2], m[2], m[3]), source)
        if not Path(template).name.startswith("_"):
            source = BLOCK_OPEN.sub(r'{%\1 block \2\3 %}{% filter own("\2") \4%}', source)
            source = BLOCK_CLOSE.sub(r"{%\1 endfilter %}{% endblock \2%}", source)
        return source, filename, uptodate


@pass_context
def own(context, text, block):
    """Block text between FROM marks; a multi-line block gets them on lines of their own, indented like its text."""
    if not text.strip():
        return text
    start, end = f"<!-- FROM src/{context.name}, блок {block} -->", f"<!-- /FROM {block} -->"
    if "\n" not in text:
        return f"{start}{text}{end}"
    body = text.lstrip("\n")
    lead = text[: len(text) - len(body)]
    first = body.splitlines()[0]
    indent = first[: len(first) - len(first.lstrip())]
    if not lead and first.startswith("- "):
        indent = "  "  # list items right after a list: a comment at column 0 would end that list
    close = f"{indent}{end}\n" if body.endswith("\n") else end
    return f"{lead}{indent}{start}\n{body}{close}"


@pass_context
def from_var(context, value, expression):
    """A value between FROM marks naming where it comes from (the variable without its filters: a "|" would split
    a Markdown table row); a gap - between SET marks naming its key, unless the filter plain asks for the value
    alone."""
    expression, *filters = (part.strip() for part in expression.split("|"))
    if expression in COMPUTED:
        where = COMPUTED[expression]
    elif expression == "kind.code":
        where = f"вид — начало имени файла или папка в src/: {value}"
    else:
        kind = context.get("kind")
        if kind and expression.startswith("kind."):
            expression = f"kinds.{kind['code']}.{expression[5:]}"
        key = context.get("gaps", {}).get(expression)
        if key and not any(re.match(r"plain\b", f) for f in filters):
            return f"<!-- SET: {key} -->{value}<!-- /SET -->"
        where = f"vars.toml: {expression}"
    return f"<!-- FROM {where} -->{value}<!-- /FROM -->"


CODE_SPAN = re.compile(r"`[^`\n]*`")
CODE_FENCE = re.compile(r"^([ \t]*)```[^\n]*\n.*?^[ \t]*```[ \t]*$", re.M | re.S)
FROM_TEXT = re.compile(r"<!-- FROM ((?:(?!-->).)*) -->")
SET_MARK = re.compile(r"<!-- SET: ([a-z][a-z0-9_.-]*) -->(.*?)<!-- /SET -->")  # not <key>, as text describes it


class GapInCode(ValueError):
    pass


def marks_out_of_code(text):
    """Marks inside code would show as text in a preview and be copied with the code: put them around it instead -
    on lines of their own around a fenced block, inline around a `code` span. A SET mark cannot move: its value is
    what the install replaces - a gap inside code stops the build."""
    for code in CODE_FENCE.finditer(text):
        if SET_MARK.search(code[0]):
            raise GapInCode(f"gap {SET_MARK.search(code[0])[1]} inside a code block - take it out of the code")
    for code in CODE_SPAN.finditer(CODE_FENCE.sub("", text)):
        if SET_MARK.search(code[0]):
            raise GapInCode(f"gap {SET_MARK.search(code[0])[1]} inside `code` - take it out of the backticks")

    def fence(block):
        names = FROM_TEXT.findall(block[0])
        if not names:
            return block[0]
        code = MARK_INLINE.sub("", MARK_LINE.sub("", block[0]))
        return f"{block[1]}<!-- FROM {'; '.join(names)}: строки в коде -->\n{code}\n{block[1]}<!-- /FROM -->"

    def span(code):
        names = FROM_TEXT.findall(code[0])
        if not names:
            return code[0]
        return f"<!-- FROM {'; '.join(names)} -->{MARK_INLINE.sub('', code[0])}<!-- /FROM -->"
    return CODE_SPAN.sub(span, CODE_FENCE.sub(fence, text))


def strip(text):
    """Text without the source marks: what is translated and hashed."""
    return MARK_INLINE.sub("", MARK_LINE.sub("", text))


def example(path, kind="backend", date=None):
    """A default path from vars.toml as it looks in a sample project: both document folders are docs/."""
    path = path.replace("<docs части>", "docs").replace("<docs>", "docs").replace("<вид>", kind)
    return path.replace("<ГГГГ-ММ-ДД>", date) if date else path


def named(path, kind, suffix=""):
    """A document's default file name for the kind: the last part of a vars.toml path, <вид> filled in, the suffix
    (-2, -invalid, -success) before .md."""
    name = path.rstrip("/").rsplit("/", 1)[-1].replace("<вид>", kind)
    return f"{name[:-3]}{suffix}.md" if suffix and name.endswith(".md") else name


def environment():
    env = Environment(
        loader=Loader(str(SRC)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
        autoescape=False,
    )
    env.filters["own"] = own
    env.globals["from_var"] = from_var
    env.filters["example"] = example
    env.filters["named"] = named
    env.filters["basename"] = lambda path: path.rstrip("/").rsplit("/", 1)[-1]
    env.filters["plain"] = lambda value: value
    return env


def chain(env, name):
    """The template and the templates it extends, base first."""
    names = [name]
    while True:
        tree = env.parse(env.loader.get_source(env, names[-1])[0])
        parent = next(iter(tree.find_all(nodes.Extends)), None)
        if parent is None or not isinstance(parent.template, nodes.Const):
            return list(reversed(names))
        names.append(parent.template.value)


def with_header(text, header):
    """The BUILD mark on top; a skill must start with its front matter, so there it goes right after it, and the
    front matter itself gets no marks (they would end up in the skill description)."""
    end = text.find("\n---\n", 4) + 5 if text.startswith("---\n") else 0
    return strip(text[:end]) + header + text[end:]


def digest(path):
    text = strip(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_files():
    return {p.relative_to(BUILD).as_posix(): p for p in sorted(BUILD.rglob("*")) if p.is_file()}


def compile_all():
    variables = tomllib.loads(VARS.read_text(encoding="utf-8")) | computed()
    kinds = variables.get("kinds", {})
    env = environment()
    built = set()
    for path in sorted(SRC.rglob("*")):
        rel = path.relative_to(SRC)
        if path.is_dir() or path == VARS or path.name.startswith("_"):
            continue
        out = BUILD / (rel.with_suffix("") if path.suffix == ".j2" else rel)
        out.parent.mkdir(parents=True, exist_ok=True)
        built.add(out.relative_to(BUILD).as_posix())
        if path.suffix == ".md":
            text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
            header = f"<!-- BUILD копия src/{rel.as_posix()}, без шаблона. Правим в src/. -->\n"
            out.write_text(with_header(text, header), encoding="utf-8", newline="\n")
            print(f"copied    {out.relative_to(ROOT).as_posix()}")
            continue
        if path.suffix != ".j2":
            shutil.copyfile(path, out)
            print(f"copied    {out.relative_to(ROOT).as_posix()}")
            continue
        name = rel.as_posix()
        context = dict(variables)
        kind = rel.parts[0] if len(rel.parts) > 1 else rel.name.split("-")[0]
        if kind in kinds:
            context["kind"] = {**kinds[kind], "code": kind}
        try:
            text = marks_out_of_code(env.get_template(name).render(context))
        except (TemplateError, GapInCode) as error:
            sys.exit(f"{name}: {error}")
        names = chain(env, name)
        sources = " + ".join(f"src/{n}" for n in names)
        rest = f"; текст вне меток FROM — из src/{names[0]}" if len(names) > 1 else ""
        header = f"<!-- BUILD из {sources}{rest}. Правим в src/, собираем tools/ai-build.py compile. -->\n"
        out.write_text(with_header(text, header), encoding="utf-8", newline="\n")
        print(f"compiled  {out.relative_to(ROOT).as_posix()}")
    for rel in sorted(set(build_files()) - built):
        print(f"no source build/{rel} - delete it or add its source")


def load_hashes():
    return json.loads(HASHES.read_text(encoding="utf-8")) if HASHES.exists() else {}


def translations():
    """Every source release translates -> its English file."""
    pairs = {}
    for source, target in ((BUILD, RELEASE), (DOC_RU, DOC_EN)):
        for path in sorted(source.rglob("*")):
            if path.is_file():
                pairs[path] = target / path.relative_to(source)
    if README_RU.exists():
        pairs[README_RU] = ROOT / "README.md"
    return pairs


def name(path):
    return path.relative_to(ROOT).as_posix()


def changed():
    hashes = load_hashes()
    pairs = translations()
    for source, target in pairs.items():
        if name(source) not in hashes:
            print(f"new       {name(source)} -> {name(target)}")
        elif hashes[name(source)] != digest(source):
            print(f"changed   {name(source)} -> {name(target)}")
    for gone in sorted(set(hashes) - {name(source) for source in pairs}):
        print(f"removed   {gone}")


def mark(args):
    hashes = load_hashes()
    pairs = translations()
    for arg in args:
        path = Path(arg).resolve() if Path(arg).is_absolute() else (ROOT / arg).resolve()
        if path not in pairs:
            sys.exit(f"not a source release translates: {arg}")
        hashes[name(path)] = digest(path)
        print(f"marked    {name(path)}")
    RELEASE.mkdir(exist_ok=True)
    HASHES.write_text(json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def gaps():
    """Each English file must carry the SET marks of its build/ file: the same keys and values, in the same order."""
    variables = tomllib.loads(VARS.read_text(encoding="utf-8"))
    used, bad = set(), 0
    for source, target in translations().items():
        if not source.is_relative_to(BUILD):
            continue
        want = SET_MARK.findall(source.read_text(encoding="utf-8"))
        used.update(key for key, _ in want)
        if not target.exists():
            continue
        have = SET_MARK.findall(target.read_text(encoding="utf-8"))
        if have != want:
            bad += 1
            print(f"differ    {name(target)}: build {want}, release {have}")
    for key in sorted(set(variables.get("gaps", {}).values()) - used):
        print(f"unused    gap {key}: no SET mark in build/")
    print("gaps ok" if not bad else f"{bad} file(s) differ - translate them again, SET marks as they are")
    if bad:
        sys.exit(1)


def main():
    command, args = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ("", [])
    if command == "compile" and not args:
        compile_all()
    elif command == "strip" and len(args) == 1:
        sys.stdout.write(strip(Path(args[0]).read_text(encoding="utf-8").replace("\r\n", "\n")))
    elif command == "changed" and not args:
        changed()
    elif command == "mark" and args:
        mark(args)
    elif command == "gaps" and not args:
        gaps()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
