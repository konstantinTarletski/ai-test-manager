#!/usr/bin/env python3
# file version 2.2.0-dev.1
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
          Links work in build/ too: src/ writes the links of a kind file to the common files as in release/ and in a
          project (../documents.md), compile drops ../ - all files are in one folder here; strip gives it back.
release/  English, laid out as a project's <docs>: the kit files of build/ without the FROM and BUILD marks, SET
          marks kept as they are. The common files, skills/ and tools/ (all scripts) at the top, the files
          <kind>-*.md in release/<kind>/ (in the project - <docs>/<kind>/, next to the documents of that part). A
          project copies all of it into its <docs>, without the folders of the kinds it does not need. Each file
          is there once. What goes where - [release] in vars.toml. Translated by the ai-build skill.
.claude/skills/  the kit's own skills (ai-build, tests-install) in English: not for projects, for the kit repository.
doc/      documentation: doc/ru/ written in Russian, doc/en/ - its English translation, one to one.

Release translates three things, each source into its English file:
  build/<path>  -> release/<path> (a <kind>-*.md file - release/<kind>/<path>), or .claude/skills/<path> for a kit
                   skill
  doc/ru/<path> -> doc/en/<path>        README.ru.md -> README.md
pack copies the scripts of tools/ into release/tools/. The copies are never edited by hand.
Every file of release/, the kit's own skills, the scripts of tools/, the documents of doc/ and both README carry the
release number, the same in all of them: <!-- file version <number> --> on top (a skill - after its front matter),
# file version <number> under the first line of a script; the word "kit" is never written into a project. src/ and
build/ have no number: they are what the next release is made of. The number is always three numbers (2.1.0), the human gives it; VERSION (in the root of the
repository) and .claude-plugin/plugin.json hold the same one. The next one in order after the last release (the last tag
v<number>, no tags - VERSION): 2.1.1, 2.2.0 or 3.0.0 after 2.1.0. A build on the way to it - 2.1.1-dev: the script puts
the next 2.1.1-dev.<N> itself, a new version starts from 1; the release is newer than its builds.
Every document of doc/ and both README have the link to their translation under the title: mark puts it.
build/hashes.json - for each source (path from the repository root) the hash of the text, without the marks, its
English file was translated from: a source with another hash is translated again.

A template's kind is the start of its name before the first "-" (src/e2e-test-flow.md.j2 -> e2e), or its first folder
under src/ (src/backend/README.md.j2 -> backend), when vars.toml has [kinds.<kind>]: the template then gets the
variable kind with those values and kind.code = <kind>. Kind files are flat in src/ and build/; in release/ and in a
project they are in the folder of their kind: tools/tests-install.py (skill tests-install) copies the common part of
release/ and the folders of the kinds chosen into a project's docs/, puts the project's values into the gaps, and
every link still works.

Usage (the repository root is the parent of tools/):
  python3 -I tools/ai-build.py compile
      compile src/ into build/; an undefined variable or a required block left empty stops the build;
      files in build/ without a source are listed, not deleted
  python3 -I tools/ai-build.py strip <build file>
      print the file without the source marks, the links as in release/: the text to translate
  python3 -I tools/ai-build.py changed [code|doc]
      code - only build/ (the kit), doc - only doc/ru/ and README.ru.md; none - both. Sources whose hash differs
      from hashes.json, with their English file: what to translate; removed sources; English documents in doc/en/
      with no Russian source; links of English files to Russian ones (doc/ru/, build/, README.ru.md) and of Russian
      documents to English ones (doc/en/, release/, README.md); documents without the link to their translation;
      scripts in release/tools/ that differ from tools/ (run pack); build/ files with no place in release ([release])
  python3 -I tools/ai-build.py mark <source>...
      after translating: record the hash of each given source in hashes.json; a removed source - forget its hash;
      a document - also the link to the translation under the title of both files and the number from VERSION
  python3 -I tools/ai-build.py pack
      copy the scripts of tools/ into release/tools/; list files in release/ that have no source
  python3 -I tools/ai-build.py gaps
      check that every English file, copies too, has the same SET marks, keys and values, as its build/ file
  python3 -I tools/ai-build.py version <X.Y.Z>[-dev]
      the first step of a release: is the number right - three numbers, the next one in order; not in order - WARNING
      and exit code 1: ask the human
  python3 -I tools/ai-build.py stamp <X.Y.Z>[-dev] [--anyway]
      the last step of a release: the number into every file that carries it (above), into VERSION and into
      .claude-plugin/plugin.json; refused while something is not translated or packed, or the number is not in order
      (--anyway - the human said yes to it)
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, TemplateError, nodes, pass_context

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
BUILD = ROOT / "build"
RELEASE = ROOT / "release"
KIT_SKILLS = ROOT / ".claude" / "skills"
TOOLS = ROOT / "tools"
DOC_RU = ROOT / "doc" / "ru"
DOC_EN = ROOT / "doc" / "en"
README_RU = ROOT / "README.ru.md"
VARS = SRC / "vars.toml"
HASHES = BUILD / "hashes.json"
VERSION = ROOT / "VERSION"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"

# Source marks: blocks of a compiled template go through the filter own, every {{ ... }} through from_var.
BLOCK_OPEN = re.compile(r"\{%(-?)\s*block\s+(\w+)((?:\s+\w+)*?)\s*(-?)%\}")
BLOCK_CLOSE = re.compile(r"\{%(-?)\s*endblock(?:\s+\w+)?\s*(-?)%\}")
VARIABLE = re.compile(r"\{\{(-?)\s*(.+?)\s*(-?)\}\}")
MARK = r"<!-- (?:BUILD|FROM|/FROM)\b(?:(?!-->).)*-->"
MARK_LINE = re.compile(rf"^[ \t]*{MARK}[ \t]*\n", re.MULTILINE)
MARK_INLINE = re.compile(MARK)

# Variables the build counts itself: name -> where the value comes from (for the FROM mark).
METHOD = SRC / "_test-quality.md.j2"
COMPUTED = {"criteria": "число признаков — строк таблицы в src/_test-quality.md.j2"}


def computed():
    text = METHOD.read_text(encoding="utf-8") if METHOD.exists() else ""
    return {"criteria": len(set(re.findall(r"^\| (\d+) \|", text, re.MULTILINE)))}


class Loader(FileSystemLoader):
    def get_source(self, environment, template):
        source, filename, uptodate = super().get_source(environment, template)
        source = VARIABLE.sub(lambda m: f"{{{{{m[1]} from_var({m[2]}, {m[2]!r}) {m[3]}}}}}", source)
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
CODE_FENCE = re.compile(r"^([ \t]*)```[^\n]*\n.*?^[ \t]*```[ \t]*$", re.MULTILINE | re.DOTALL)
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


LINK_TARGET = re.compile(r"(\]\()([^()\n]+)(\))")


def links_in_build(text, kind):
    """The links as they work in build/: no source marks inside a link target (they break the link); a kind file lies
    next to the common files there, not a folder below them as in release/ - its links to them lose ../."""

    def fix(link):
        target = MARK_INLINE.sub("", link[2])
        return link[1] + (target.removeprefix("../") if kind else target) + link[3]

    return LINK_TARGET.sub(fix, text)


def source_text(path):
    """The text of a source as its English file has it: without the source marks and the release number; a kind file of
    build/ goes into the folder of its kind in release/ - its links to the common files get ../ back."""
    text = strip(bare(path))
    kind = path.name.split("-")[0]
    if path.parent != BUILD or kind not in tomllib.loads(VARS.read_text(encoding="utf-8")).get("kinds", {}):
        return text

    def fix(link):
        own = re.match(rf"{re.escape(kind)}-|\.\./|#|/|[a-z][a-z0-9+.-]*:", link[2], re.IGNORECASE)
        return link[0] if own else f"{link[1]}../{link[2]}{link[3]}"

    return LINK_TARGET.sub(fix, text)


def example(path, kind="backend", date=None):
    """A default path from vars.toml as it looks in a sample project: <docs> is docs/, the part folder docs/<kind>/,
    the work folder (<WORK>) is the first work of the kind, started the same day."""
    path = path.replace("<WORK>", "<docs части>/<вид>-work-<N>-<ГГГГ-ММ-ДД>").replace("<N>", "1")
    path = path.replace("<docs части>", "docs/<вид>").replace("<docs>", "docs").replace("<вид>", kind)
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
    return hashlib.sha256(source_text(path).encode("utf-8")).hexdigest()


def build_files():
    """The compiled files of build/; hashes.json there is the translation record, not a kit file."""
    return {p.relative_to(BUILD).as_posix(): p for p in sorted(BUILD.rglob("*")) if p.is_file() and p != HASHES}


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
            text = links_in_build(text, len(rel.parts) == 1 and rel.name.split("-")[0] in kinds)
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
        text = links_in_build(text, len(rel.parts) == 1 and kind in kinds)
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


def release_plan():
    """build/ file -> its English file (a list of one); script of tools/ -> its copy in release/tools/; build/ files
    with no place in release."""
    variables = tomllib.loads(VARS.read_text(encoding="utf-8"))
    kinds, rel = list(variables.get("kinds", {})), variables.get("release", {})
    files, unplaced = {}, []
    for path in build_files().values():
        name = path.relative_to(BUILD).as_posix()
        parts = name.split("/")
        if name in rel.get("skip", []):
            continue
        if parts[0] == "skills" and len(parts) > 2 and parts[1] in rel.get("kit_skills", []):
            files[path] = [KIT_SKILLS / "/".join(parts[1:])]
        elif (
            parts[0] == "skills"
            and len(parts) > 2
            and parts[1] in rel.get("skills", [])
            or name in rel.get("common", [])
        ):
            files[path] = [RELEASE / name]
        elif len(parts) == 1 and name.split("-")[0] in kinds:
            files[path] = [RELEASE / name.split("-")[0] / name]  # in the project - <docs>/<kind>/
        else:
            unplaced.append(path)
    tools = {}
    for script in rel.get("tools", []) + [s for kind in kinds for s in variables["kinds"][kind].get("tools", [])]:
        tools[TOOLS / script] = [RELEASE / "tools" / script]
    return files, tools, unplaced


def translations():
    """Every source release translates -> its English file."""
    pairs = {path: targets[0] for path, targets in release_plan()[0].items()}
    for path in sorted(DOC_RU.rglob("*")):
        if path.is_file():
            pairs[path] = DOC_EN / path.relative_to(DOC_RU)
    if README_RU.exists():
        pairs[README_RU] = ROOT / "README.md"
    return pairs


def copies():
    """(original, copy) of every copy in release/: the scripts of tools/ in release/tools/."""
    files, tools, _ = release_plan()
    pairs = [(targets[0], copy) for targets in files.values() for copy in targets[1:]]
    return pairs + [(script, copy) for script, targets in tools.items() for copy in targets]


NUMBER = r"\d+(?:\.\d+)+(?:-dev\.\d+)?"  # 2.0, 2.0.1, 2.0.1-dev.3
STAMP = re.compile(rf"^(?:<!-- file version {NUMBER} -->|# file version {NUMBER})\n", re.MULTILINE)


def bare(path):
    """The text without the release number: a copy is the same as its original whatever number they carry."""
    return STAMP.sub("", path.read_text(encoding="utf-8").replace("\r\n", "\n"), count=1)


def with_number(path, text, number):
    """The text (without a number) with the release number on its place."""
    if path.suffix == ".py":
        first, _, rest = text.partition("\n") if text.startswith("#!") else ("", "", text)
        return f"{first}\n# file version {number}\n{rest}" if first else f"# file version {number}\n{rest}"
    end = text.find("\n---\n", 4) + 5 if text.startswith("---\n") else 0
    return f"{text[:end]}<!-- file version {number} -->\n{text[end:]}"


def same(a, b):
    return b.exists() and bare(a) == bare(b)


def copy_file(original, copy):
    copy.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(original, copy)
    print(f"copied    {name(original)} -> {name(copy)}")


def name(path):
    return path.relative_to(ROOT).as_posix()


def is_code(path):
    return path.is_relative_to(BUILD)


LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)\s]*)?\)")


def links(path):
    """(link, the path it leads to) of every link inside the repository; code blocks are skipped."""
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
    inside = [link for link in LINK.findall(text) if not link.startswith(("http:", "https:", "mailto:"))]
    return [(link, (path.parent / link).resolve()) for link in inside]


def foreign_links(path, translation, places):
    """Links of a file to the .md files of the other language, which lie in places; the link of a document to its own
    translation is fine. Folders are fine: a link to build/ shows the folder."""
    return [
        link
        for link, to in links(path)
        if to.suffix == ".md" and to != translation and any(to.is_relative_to(place) for place in places)
    ]


def russian_links(english, source):
    """Links of an English file that lead to a Russian one - doc/ru/, build/ or README.ru.md."""
    return foreign_links(english, None if is_code(source) else source, [README_RU, DOC_RU, BUILD])


def english_links(russian, target):
    """Links of a Russian document to an English one - doc/en/, release/, the kit's skills, README.md."""
    return foreign_links(russian, target, [ROOT / "README.md", DOC_EN, RELEASE, KIT_SKILLS])


def english_of(source):
    """' -> <English file>' of a document source, known from its path alone; '' for a build/ file."""
    if source == name(README_RU):
        return " -> README.md"
    if source.startswith("doc/ru/"):
        return " -> doc/en/" + source[len("doc/ru/") :]
    return ""


def changed(scope=None):
    """Prints what is to be done before a release; returns how many lines."""
    lines = []

    def say(line):
        print(line)
        lines.append(line)

    hashes = load_hashes()
    pairs = {s: t for s, t in translations().items() if scope is None or is_code(s) == (scope == "code")}
    for source, target in pairs.items():
        if name(source) not in hashes:
            say(f"new       {name(source)} -> {name(target)}")
        elif hashes[name(source)] != digest(source):
            say(f"changed   {name(source)} -> {name(target)}")
        if target.exists() and target.suffix == ".md":
            for link in russian_links(target, source):
                say(f"ru link   {name(target)} -> {link} - link the English file")
        if not is_code(source) and source.suffix == ".md":
            for link in english_links(source, target):
                say(f"en link   {name(source)} -> {link} - link the Russian file")
            for path, other in ((source, target), (target, source)):
                if path.exists() and other not in [to for _, to in links(path)]:
                    say(f"no lang   {name(path)} has no link to {name(other)} - mark {name(source)} puts it")
    known = {name(source) for source in translations()}
    for gone in sorted(set(hashes) - known):
        if scope is None or gone.startswith("build/") == (scope == "code"):
            say(f"removed   {gone}{english_of(gone)} - delete the English file, then mark {gone}")
    if scope != "code":
        sources = {target for source, target in translations().items() if not is_code(source)}
        for path in sorted(DOC_EN.rglob("*")) if DOC_EN.exists() else []:
            if path.is_file() and path not in sources:
                say(f"no source {name(path)} - delete it or add its Russian source in doc/ru/")
    if scope == "doc":
        return len(lines)
    for original, copy in copies():
        if original.exists() and not same(original, copy):
            say(f"copy      {name(original)} -> {name(copy)} differs - run pack")
    for path in release_plan()[2]:
        say(f"no place  {name(path)} - add it to [release] in vars.toml")
    return len(lines)


LANGUAGE_LINE = re.compile(r"^(?:\[English\]\([^)]*\) \| Русский|English \| \[Русский\]\([^)]*\))\n\n?", re.MULTILINE)


def document_top(russian, english):
    """The top of both files: the number from VERSION and, under the title, the line with the link to the
    translation; a right one is left as it is."""
    number = VERSION.read_text(encoding="utf-8").strip()
    for path, other, line in (
        (russian, english, "[English]({}) | Русский"),
        (english, russian, "English | [Русский]({})"),
    ):
        text = bare(path)
        line = line.format(Path(os.path.relpath(other, path.parent)).as_posix())
        if f"\n{line}\n" not in text:
            title, _, rest = LANGUAGE_LINE.sub("", text, count=1).partition("\n")
            if not title.startswith("# "):
                sys.exit(f"{name(path)}: the first line is not a title - put the line by hand: {line}")
            text = "{}\n\n{}\n\n{}".format(title, line, rest.lstrip("\n"))
            print(f"linked    {name(path)} -> {name(other)}")
        path.write_text(with_number(path, text, number), encoding="utf-8", newline="\n")


def mark(args):
    hashes = load_hashes()
    pairs = translations()
    for arg in args:
        path = Path(arg).resolve() if Path(arg).is_absolute() else (ROOT / arg).resolve()
        if path not in pairs and not path.exists() and path.is_relative_to(ROOT) and name(path) in hashes:
            del hashes[name(path)]
            print(f"forgot    {name(path)} - its source is gone")
            continue
        if path not in pairs:
            sys.exit(f"not a source release translates: {arg}")
        if not pairs[path].exists():
            sys.exit(f"not marked {name(path)}: no {name(pairs[path])} yet - translate it first")
        if not is_code(path) and path.suffix == ".md":
            document_top(path, pairs[path])
        hashes[name(path)] = digest(path)
        print(f"marked    {name(path)}")
        for original, copy in copies():
            if original == pairs[path] and original.exists() and not same(original, copy):
                copy_file(original, copy)
    RELEASE.mkdir(exist_ok=True)
    HASHES.write_text(json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def pack():
    missing = [name(original) for original, _ in copies() if not original.exists()]
    if missing:
        sys.exit(f"nothing packed, no such files of [release] in vars.toml: {', '.join(missing)}")
    for original, copy in copies():
        if not same(original, copy):
            copy_file(original, copy)
    files, tools, _ = release_plan()
    known = {t for targets in files.values() for t in targets} | {t for targets in tools.values() for t in targets}
    for path in sorted(RELEASE.rglob("*")):
        if path.is_file() and path not in (HASHES, VERSION) and path not in known:
            print(f"no source {name(path)} - delete it or add its source")
    print("packed")


def release_files():
    files, tools, _ = release_plan()
    return sorted(
        {t for ts in files.values() for t in ts if t.is_relative_to(RELEASE)} | {t for ts in tools.values() for t in ts}
    )


def numbered_files():
    """Every file that carries the release number: release/, the kit's own skills, tools/, the documents, README."""
    documents = [path for pair in translations().items() if not is_code(pair[0]) for path in pair]
    skills = [target for targets in release_plan()[0].values() for target in targets]
    found = {*release_files(), *skills, *TOOLS.glob("*.py"), *documents}
    return sorted(path for path in found if path.suffix in (".md", ".py") and path.exists())


def last_release():
    """The last released number: the highest tag v<X.Y.Z>; no tags or no git - VERSION."""
    try:
        done = subprocess.run(["git", "-C", str(ROOT), "tag", "-l", "v*"], capture_output=True, text=True, check=False)
        tags = done.stdout.split()
    except OSError:
        tags = []
    found = [tuple(map(int, tag[1:].split("."))) for tag in tags if re.fullmatch(r"v\d+\.\d+\.\d+", tag)]
    if found:
        return max(found)
    old = re.match(r"(\d+)\.(\d+)\.(\d+)", VERSION.read_text(encoding="utf-8")) if VERSION.exists() else None
    return tuple(map(int, old.groups())) if old else (0, 0, 0)


def check_version(given, anyway=False):
    """The full number of what is given: 2.1.1 - itself, 2.1.1-dev - the next 2.1.1-dev.<N>. The three numbers must
    be the next ones in order after the last release; not in order - a warning and stop."""
    found = re.fullmatch(r"(\d+\.\d+\.\d+)(-dev(?:\.(\d+))?)?", given)
    if not found:
        sys.exit(f"ERROR version {given}: exactly three numbers are needed, for example 2.1.1 or 2.1.1-dev")
    base, dev, build = found.groups()
    number = base
    major, minor, patch = last_release()
    following = [f"{major}.{minor}.{patch + 1}", f"{major}.{minor + 1}.0", f"{major + 1}.0.0"]
    now = VERSION.read_text(encoding="utf-8").strip() if VERSION.exists() else ""
    in_order = base in following or now.startswith(f"{base}-dev.")  # its builds are going on
    if dev:
        old = re.fullmatch(rf"{re.escape(base)}-dev\.(\d+)", now)
        number = f"{base}-dev.{int(old[1]) + 1 if old else 1}"
        in_order = in_order and (build is None or given == number)
        following = [f"{version}-dev" for version in following]
        number = given if build else number
    if in_order:
        print(f"version   {number}, in order after {major}.{minor}.{patch}")
        return number
    print(f"WARNING   version {number} is not in order after {major}.{minor}.{patch}: next is {' or '.join(following)}")
    if not anyway:
        sys.exit(1)
    return number


def stamp(given, anyway=False):
    """The number into every file that carries it, the same in all files."""
    number = check_version(given, anyway)
    if changed("code"):
        sys.exit("nothing stamped: first the lines above")
    missing = [name(path) for path in release_files() if not path.exists()]
    if missing:
        sys.exit(f"nothing stamped, translate or pack first: {', '.join(missing)}")
    files = numbered_files()
    for path in files:
        path.write_text(with_number(path, bare(path), number), encoding="utf-8", newline="\n")
    VERSION.write_text(number + "\n", encoding="utf-8", newline="\n")
    plugin, found = re.subn(r'("version":\s*)"[^"]*"', rf'\g<1>"{number}"', PLUGIN.read_text(encoding="utf-8"), count=1)
    if not found:
        sys.exit(f"no version in {name(PLUGIN)}")
    PLUGIN.write_text(plugin, encoding="utf-8", newline="\n")
    print(f"stamped   {len(files)} files, VERSION and {name(PLUGIN)}: file version {number}")


def gaps():
    """Each English file, copies too, must carry the SET marks of its build/ file: the same keys and values, in the
    same order."""
    variables = tomllib.loads(VARS.read_text(encoding="utf-8"))
    used, bad = set(), 0
    for source, targets in release_plan()[0].items():
        want = SET_MARK.findall(source.read_text(encoding="utf-8"))
        used.update(key for key, _ in want)
        for target in targets:
            if not target.exists():
                bad += 1
                print(f"missing   {name(target)} - translate {name(source)}")
                continue
            have = SET_MARK.findall(target.read_text(encoding="utf-8"))
            if have != want:
                bad += 1
                print(f"differ    {name(target)}: build {want}, release {have}")
    for key in sorted(set(variables.get("gaps", {}).values()) - used):
        print(f"unused    gap {key}: no SET mark in build/")
    print("gaps ok" if not bad else f"{bad} file(s) differ or missing - translate them, SET marks as they are")
    if bad:
        sys.exit(1)


def main():
    command, args = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ("", [])
    if command == "compile" and not args:
        compile_all()
    elif command == "strip" and len(args) == 1:
        sys.stdout.write(source_text(Path(args[0]).resolve()))
    elif command == "changed" and args in ([], ["code"], ["doc"]):
        changed(args[0] if args else None)
    elif command == "mark" and args:
        mark(args)
    elif command == "pack" and not args:
        pack()
    elif command == "version" and len(args) == 1:
        check_version(args[0])
    elif command == "stamp" and (len(args) == 1 or args[1:] == ["--anyway"]):
        stamp(args[0], anyway=len(args) > 1)
    elif command == "gaps" and not args:
        gaps()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
