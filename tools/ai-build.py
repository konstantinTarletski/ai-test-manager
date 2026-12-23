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
Every file of release/ carries the release number, the same in all of them: <!-- file version <number> --> on top (a
skill - after its front matter), # file version <number> under the first line of a script; the word "kit" is never
written into a project. An intermediate build is <version>-dev.<N>,
the real release is <version> itself, so a release is always newer than its builds (2.1.0-dev.5 < 2.1.0). stamp puts
the next build number into all files at the end of every build: version from [release] of vars.toml, N + 1 (a new
version starts again from 1); stamp --release puts the version itself - after it the next build needs a new version;
VERSION (in the root of the repository) and .claude-plugin/plugin.json hold the same number.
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
      documents to English ones (doc/en/, release/, README.md); scripts in release/tools/ that differ from tools/ (run pack); build/ files with no
      place in release ([release])
  python3 -I tools/ai-build.py mark <source>...
      after translating: record the hash of each given source in hashes.json; a removed source - forget its hash
  python3 -I tools/ai-build.py pack
      copy the scripts of tools/ into release/tools/; list files in release/ that have no source
  python3 -I tools/ai-build.py gaps
      check that every English file, copies too, has the same SET marks, keys and values, as its build/ file
  python3 -I tools/ai-build.py stamp [--release]
      the last step of a build: the next number <version>-dev.<N> into every file of release/, into VERSION and
      into .claude-plugin/plugin.json; --release - the version itself, for the real release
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


LINK_TARGET = re.compile(r"(\]\()([^()\n]+)(\))")


def links_in_build(text, kind):
    """The links as they work in build/: no source marks inside a link target (they break the link); a kind file lies
    next to the common files there, not a folder below them as in release/ - its links to them lose ../."""
    def fix(link):
        target = MARK_INLINE.sub("", link[2])
        return link[1] + (target.removeprefix("../") if kind else target) + link[3]
    return LINK_TARGET.sub(fix, text)


def source_text(path):
    """The text of a source as its English file has it: without the source marks; a kind file of build/ goes into the
    folder of its kind in release/ - its links to the common files get ../ back."""
    text = strip(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
    kind = path.name.split("-")[0]
    if path.parent != BUILD or kind not in tomllib.loads(VARS.read_text(encoding="utf-8")).get("kinds", {}):
        return text

    def fix(link):
        own = re.match(rf"{re.escape(kind)}-|\.\./|#|/|[a-z][a-z0-9+.-]*:", link[2], re.I)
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
        elif parts[0] == "skills" and len(parts) > 2 and parts[1] in rel.get("skills", []) or name in rel.get("common", []):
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
STAMP = re.compile(rf"^(?:<!-- file version {NUMBER} -->|# file version {NUMBER})\n", re.M)
VERSION_NUMBER = re.compile(r"(\d+(?:\.\d+)+)(?:-dev\.(\d+))?")


def bare(path):
    """The text without the release number: a copy is the same as its original whatever number they carry."""
    return STAMP.sub("", path.read_text(encoding="utf-8").replace("\r\n", "\n"), count=1)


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


def russian_links(english):
    """Links of an English file that lead to a Russian one - doc/ru/, build/ or README.ru.md; the link of README.md
    to README.ru.md (the other language) is fine. Folders are fine: a link to build/ shows the folder."""
    text = re.sub(r"```.*?```", "", english.read_text(encoding="utf-8"), flags=re.S)
    found = []
    for target in LINK.findall(text):
        if target.startswith(("http:", "https:", "mailto:")):
            continue
        path = (english.parent / target).resolve()
        if path == README_RU and english == ROOT / "README.md":
            continue
        if path.suffix == ".md" and (path == README_RU or path.is_relative_to(DOC_RU) or path.is_relative_to(BUILD)):
            found.append(target)
    return found


def english_links(russian):
    """Links of a Russian document to an English one - doc/en/, release/, the kit's skills, README.md; the link of
    README.ru.md to README.md (the other language) is fine. Folders are fine: a link to release/ shows the folder."""
    text = re.sub(r"```.*?```", "", russian.read_text(encoding="utf-8"), flags=re.S)
    english = [DOC_EN, RELEASE, ROOT / ".claude" / "skills"]
    found = []
    for target in LINK.findall(text):
        if target.startswith(("http:", "https:", "mailto:")):
            continue
        path = (russian.parent / target).resolve()
        if path == ROOT / "README.md" and russian == README_RU:
            continue
        if path.suffix == ".md" and (path == ROOT / "README.md" or any(path.is_relative_to(e) for e in english)):
            found.append(target)
    return found


def english_of(source):
    """' -> <English file>' of a document source, known from its path alone; '' for a build/ file."""
    if source == name(README_RU):
        return " -> README.md"
    if source.startswith("doc/ru/"):
        return " -> doc/en/" + source[len("doc/ru/"):]
    return ""


def changed(scope=None):
    hashes = load_hashes()
    pairs = {s: t for s, t in translations().items() if scope is None or is_code(s) == (scope == "code")}
    for source, target in pairs.items():
        if name(source) not in hashes:
            print(f"new       {name(source)} -> {name(target)}")
        elif hashes[name(source)] != digest(source):
            print(f"changed   {name(source)} -> {name(target)}")
        if target.exists() and target.suffix == ".md":
            for link in russian_links(target):
                print(f"ru link   {name(target)} -> {link} - link the English file")
        if not is_code(source) and source.suffix == ".md":
            for link in english_links(source):
                print(f"en link   {name(source)} -> {link} - link the Russian file")
    known = {name(source) for source in translations()}
    for gone in sorted(set(hashes) - known):
        if scope is None or gone.startswith("build/") == (scope == "code"):
            print(f"removed   {gone}{english_of(gone)} - delete the English file, then mark {gone}")
    if scope != "code":
        sources = {target for source, target in translations().items() if not is_code(source)}
        for path in sorted(DOC_EN.rglob("*")) if DOC_EN.exists() else []:
            if path.is_file() and path not in sources:
                print(f"no source {name(path)} - delete it or add its Russian source in doc/ru/")
    if scope == "doc":
        return
    for original, copy in copies():
        if original.exists() and not same(original, copy):
            print(f"copy      {name(original)} -> {name(copy)} differs - run pack")
    for path in release_plan()[2]:
        print(f"no place  {name(path)} - add it to [release] in vars.toml")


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
        hashes[name(path)] = digest(path)
        print(f"marked    {name(path)}")
        for original, copy in copies():
            if original == pairs[path] and original.exists() and not same(original, copy):
                copy_file(original, copy)
    RELEASE.mkdir(exist_ok=True)
    HASHES.write_text(json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def pack():
    for original, copy in copies():
        if not original.exists():
            print(f"missing   {name(original)} - translate it first")
        elif not same(original, copy):
            copy_file(original, copy)
    files, tools, _ = release_plan()
    known = {t for targets in files.values() for t in targets} | {t for targets in tools.values() for t in targets}
    for path in sorted(RELEASE.rglob("*")):
        if path.is_file() and path not in (HASHES, VERSION) and path not in known:
            print(f"no source {name(path)} - delete it or add its source")
    print("packed")


def release_files():
    files, tools, _ = release_plan()
    return sorted({t for ts in files.values() for t in ts if t.is_relative_to(RELEASE)} |
                  {t for ts in tools.values() for t in ts})


def stamp(release=False):
    """The next number into every file of release/, the same in all files: <version>-dev.<N> for a build, <version>
    for the real release."""
    version = str(tomllib.loads(VARS.read_text(encoding="utf-8")).get("release", {}).get("version", "0.0"))
    old = VERSION_NUMBER.fullmatch(VERSION.read_text(encoding="utf-8").strip()) if VERSION.exists() else None
    if old and old[1] == version and old[2] is None and not release:
        sys.exit(f"version {version} is released already - set the next version in [release] of vars.toml")
    if release:
        number = version
    else:
        number = f"{version}-dev.{int(old[2]) + 1 if old and old[1] == version else 1}"
    done = 0
    for path in release_files():
        if not path.exists():
            print(f"missing   {name(path)} - translate or pack it first")
            continue
        text = bare(path)
        if path.suffix == ".py":
            first, _, rest = text.partition("\n") if text.startswith("#!") else ("", "", text)
            text = f"{first}\n# file version {number}\n{rest}" if first else f"# file version {number}\n{rest}"
        elif text.startswith("---\n"):
            end = text.find("\n---\n", 4) + 5
            text = f"{text[:end]}<!-- file version {number} -->\n{text[end:]}"
        else:
            text = f"<!-- file version {number} -->\n{text}"
        path.write_text(text, encoding="utf-8", newline="\n")
        done += 1
    VERSION.write_text(number + "\n", encoding="utf-8", newline="\n")
    plugin, found = re.subn(r'("version":\s*)"[^"]*"', rf'\g<1>"{number}"', PLUGIN.read_text(encoding="utf-8"), count=1)
    if not found:
        sys.exit(f"no version in {name(PLUGIN)}")
    PLUGIN.write_text(plugin, encoding="utf-8", newline="\n")
    print(f"stamped   {done} files, VERSION and {name(PLUGIN)}: file version {number}" +
          (f" (was {old[0]})" if old else ""))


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
        sys.stdout.write(source_text(Path(args[0]).resolve()))
    elif command == "changed" and args in ([], ["code"], ["doc"]):
        changed(args[0] if args else None)
    elif command == "mark" and args:
        mark(args)
    elif command == "pack" and not args:
        pack()
    elif command == "stamp" and args in ([], ["--release"]):
        stamp(release=bool(args))
    elif command == "gaps" and not args:
        gaps()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
