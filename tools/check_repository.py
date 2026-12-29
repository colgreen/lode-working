"""Check the Lode Working checkout and the example projects without writing files."""

from dataclasses import dataclass
from functools import cached_property
from pathlib import Path, PurePosixPath
import posixpath
import subprocess
import sys
from urllib.parse import unquote, urlsplit

try:
    from markdown_it import MarkdownIt
    from markdown_it.rules_inline import image, link
    from mdit_py_plugins.anchors import anchors_plugin
except ModuleNotFoundError as error:
    raise SystemExit(f"{error}. Run python -m pip install -r tools/requirements.txt") from error


def with_line_number(rule):
    """Block tokens have line numbers. Record where each link starts within its block."""
    def parse(state, silent):
        start, first = state.pos, len(state.tokens)
        if not rule(state, silent):
            return False
        if not silent:
            for token in state.tokens[first:]:
                if token.type in ("link_open", "image"):
                    token.meta["line"] = state.src.count("\n", 0, start)
                    break
        return True

    return parse


MARKDOWN = MarkdownIt().enable(["table", "strikethrough"]).use(anchors_plugin, max_level=6)
MARKDOWN.inline.ruler.at("link", with_line_number(link))
MARKDOWN.inline.ruler.at("image", with_line_number(image))
MARKDOWN_SUFFIXES = (".md", ".markdown")


@dataclass(frozen=True)
class Document:
    source: str
    text: str
    offset: int = 0  # Lines before an example in its source file.

    @cached_property
    def tokens(self):
        return MARKDOWN.parse(self.text)

    def location(self, line):
        return f"{self.source}:{self.offset + line}"

    def links(self):
        for block in self.tokens:
            if block.type != "inline":
                continue
            for child in block.children:
                if child.type in ("link_open", "image"):
                    line = block.map[0] + 1 + child.meta.get("line", 0)
                    yield line, child.attrs["src" if child.type == "image" else "href"]


def check_links(docs: dict[str, Document], other_files=()) -> list[str]:
    """Resolve links within one project. Only Markdown files need their contents read."""
    files = set(docs).union(other_files)
    directories = {str(parent) for name in files for parent in PurePosixPath(name).parents}
    headings = {
        name: {t.attrGet("id") for t in doc.tokens if t.type == "heading_open"}
        for name, doc in docs.items()
    }
    errors = []
    for name, doc in docs.items():
        for line, href in doc.links():
            where = doc.location(line)
            if name != doc.source:
                where += f" ({name})"
            try:
                url = urlsplit(href)
            except ValueError as error:
                errors.append(f"{where}: invalid link {href!r} ({error})")
                continue
            if url.scheme or url.netloc:
                continue
            path, fragment = unquote(url.path), unquote(url.fragment)
            target = name
            if path:
                base = "" if path.startswith("/") else posixpath.dirname(name)
                target = posixpath.normpath(posixpath.join(base, path.lstrip("/")))
            if target not in files and target not in directories:
                errors.append(f"{where}: {href!r} points to missing path {target!r}")
            elif (fragment and target.lower().endswith(MARKDOWN_SUFFIXES)
                  and fragment not in headings.get(target, ())):
                errors.append(f"{where}: {href!r} has no matching heading in {target}")
    return errors


# Each example names its own files. Never infer supporting files from the links under test.
RULES = "AGENTS.md"
CORE = "lode-working.md"
SUMMARY = "memory/summary.md"
EXAMPLES = (
    ("setup.md", "monthly-report-example", (SUMMARY,),
     {"reports/demand.sql", "tests/test_demand.py"}),
    ("profiles/software.md", "maintaining-an-energy-billing-service",
     (RULES, SUMMARY, "memory/plans/invoice-reprints.md"),
     {"docs/billing-rules.md", "tests/test_billing.py", "tests/test_invoices.py"}),
    ("profiles/research.md", "writing-a-railway-history",
     (RULES, SUMMARY, "notes/east-mill.md"),
     {"sources/diary.md", "sources/notice.md", "plates.md"}),
)


def example(doc, section, filename, errors):
    """Find a Markdown fence by section and the filename in the paragraph introducing it."""
    matches = []
    active = False
    line = 1
    for i, token in enumerate(doc.tokens):
        if token.level:
            continue
        if token.type == "heading_open":
            active = token.attrGet("id") == section
            if active:
                line = token.map[0] + 1
        if not active or token.type != "fence" or token.info.strip() != "markdown":
            continue
        if filename:
            if doc.tokens[i - 1].type != "paragraph_close":
                continue
            if not any(t.type == "code_inline" and t.content == filename
                       for t in doc.tokens[i - 2].children):
                continue
        matches.append(token)
    if len(matches) != 1:
        label = filename or "the startup template"
        errors.append(f"{doc.location(line)}: expected one Markdown example for {label} "
                      f"under #{section}, found {len(matches)}")
        return None
    fence = matches[0]
    if not fence.content.strip():
        errors.append(f"{doc.location(fence.map[0] + 1)}: empty example under #{section}")
        return None
    return Document(doc.source, fence.content, fence.map[0] + 1)


def check_startup(template, rules):
    """Compare just the opening instructions, allowing titles and local rules to vary."""
    paragraph = next((t for t in rules.tokens if t.type == "paragraph_open" and t.level == 0), None)
    start, end = paragraph.map if paragraph else (0, 0)
    actual = rules.text.splitlines()[start:end]
    errors = []
    for i, expected in enumerate(template.text.splitlines()):
        found = actual[i] if i < len(actual) else "<missing>"
        if expected != found:
            errors.append(f"{rules.location(start + i + 1)}: startup differs from "
                          f"{template.location(i + 1)}: expected {expected!r}, found {found!r}")
    return errors


def check_examples(docs: dict[str, Document]) -> list[str]:
    required = [RULES, CORE] + [source for source, *_ in EXAMPLES]
    errors = [f"{name}:1: required file is missing" for name in required if name not in docs]
    template = None
    if "setup.md" in docs:
        template = example(docs["setup.md"], "what-to-customise", None, errors)
        if template and len(template.text.splitlines()) != 3:
            errors.append(f"{template.location(1)}: expected three startup lines")
            template = None
        if template and RULES in docs:
            errors.extend(check_startup(template, docs[RULES]))

    for source, section, names, support in EXAMPLES:
        if source not in docs:
            continue
        project = {}
        for name in names:
            block = example(docs[source], section, name, errors)
            if block:
                project[name] = block
        if template and RULES in project:
            errors.extend(check_startup(template, project[RULES]))
        elif template and source == "setup.md":
            project[RULES] = template
        if CORE in docs:
            project[CORE] = docs[CORE]
        errors.extend(check_links(project, support | {"lode-working.LICENSE"}))
    return errors


def check_repository(root: Path) -> int:
    # Read current contents, including visible new files, never a stale index snapshot.
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root
    ).decode("utf-8").split("\0")
    docs, other_files, errors = {}, set(), []
    for name in sorted(filter(None, paths)):
        path = root / name
        if path.is_symlink() or not path.is_file():
            continue
        if path.suffix.lower() in MARKDOWN_SUFFIXES:
            try:
                docs[name] = Document(name, path.read_text(encoding="utf-8-sig"))
            except (OSError, UnicodeError) as error:
                errors.append(f"{name}: {error}")
        else:
            other_files.add(name)

    errors.extend(check_links(docs, other_files))
    errors.extend(check_examples(docs))
    if errors:
        for error in dict.fromkeys(errors):  # The shared core appears in every project.
            print(error, file=sys.stderr)
        return 1
    print(f"Checked {len(docs)} Markdown files, startup instructions "
          f"and {len(EXAMPLES)} example projects.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(check_repository(Path(__file__).resolve().parents[1]))
    except (OSError, subprocess.CalledProcessError, UnicodeError) as error:
        sys.exit(f"Cannot read checkout: {error}")
