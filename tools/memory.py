#!/usr/bin/env python3
"""Project memory under memory/: what sessions learned and what the operator ordered.

    python3 tools/memory.py new <name> "<when to open it>" --type TYPE (--area AREA | --operator) [--title "<title>"]
    python3 tools/memory.py index
    python3 tools/memory.py check

A note is one topic in one file: `memory/<name>.md` holds for every deployment,
`memory/operator/<name>.md` is an order or a fact of this deployment and stays
out of another organization's copy (config/fork-manifest.yaml). `new` writes the
frame of a note and the index. `index` rewrites memory/MEMORY.md from the notes:
the file is generated, never edited. `check` reads only: the front block, the
headings, links that resolve, an index that matches and fits what a harness
loads, and no note left in the old place. tools/test_memory.py runs `check` on
the real directory, so the gate enforces it.

Every harness reads the same files. Claude Code loads the index through its
memory link (.claude/hooks/setup-memory.sh), OpenCode through `instructions` of
opencode.jsonc. The contract is docs/adr/0091.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIR = "memory"
OPERATOR = "operator"
INDEX = "MEMORY.md"
OLD_DIR = ".claude/memory"

TYPES = ("feedback", "project", "reference", "user")
# The groups of the index, in its order. A note under memory/operator/ needs no area.
AREAS = {"pipeline": "Pipeline and verification",
         "sources": "Sources and research",
         "operations": "Operations",
         "site": "Site"}
OPERATOR_GROUP = "Orders and decisions of the operator (this deployment only)"
SECTIONS = ("Rules", "Facts", "Order", "How to apply", "Recorded elsewhere")
DESCRIPTION_MAX = 170   # characters of one index line's description
# What a harness loads of the index at session start: Claude Code reads the first 200 lines or 25 KB.
INDEX_MAX_LINES = 200
INDEX_MAX_BYTES = 25_000

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^(```|~~~)")

HEADER = f"""# Project memory

What sessions learned and what the operator ordered, for every harness. This index is loaded into every main session. Open a note when its line names what you are about to do.

- A decision and its reasons go to `docs/adr/`. A rule every session needs goes to `AGENTS.md`, a rule of one phase to its prompt. A note keeps what stands nowhere else: a trap, a recipe, how to apply an order.
- Write a note with `python3 tools/memory.py new <name> "<when to open it>" --type feedback --area pipeline`. With `--operator` in place of `--area` it is an order or a fact of this deployment, which stays out of another organization's copy.
- After every change run `python3 tools/memory.py index` and commit `memory/`. Memory that does not reach the main branch did not happen.
- Remove a note, or a line of one, when it is recorded elsewhere or no longer holds.

This file is generated from the notes. Never edit it.
"""


class Note:
    def __init__(self, path: Path, root: Path) -> None:
        self.path = path
        self.rel = path.relative_to(root / DIR).as_posix()
        self.operator = self.rel.startswith(OPERATOR + "/")
        self.text = path.read_text(encoding="utf-8")
        self.front: dict = {}
        self.body = self.text
        self.front_error = ""
        m = FRONT_RE.match(self.text)
        if not m:
            self.front_error = "no front block between two `---` lines at the top"
            return
        self.body = self.text[m.end():]
        try:
            data = yaml.safe_load(m.group(1))
        except yaml.YAMLError as exc:
            self.front_error = f"the front block is no YAML ({str(exc).splitlines()[0]})"
            return
        if not isinstance(data, dict):
            self.front_error = "the front block holds no keys"
            return
        self.front = data

    @property
    def type(self) -> object:
        """Claude Code writes the type under `metadata` in some versions: both places count."""
        meta = self.front.get("metadata")
        return self.front.get("type") or (meta.get("type") if isinstance(meta, dict) else None)

    @property
    def description(self) -> str:
        value = self.front.get("description")
        return value.strip() if isinstance(value, str) else ""

    def lines(self) -> list[str]:
        """The body without fenced code, where a `#` starts a comment and a bracket is no link."""
        out, fenced = [], False
        for ln in self.body.splitlines():
            if FENCE_RE.match(ln.strip()):
                fenced = not fenced
                continue
            if not fenced:
                out.append(ln)
        return out

    @property
    def title(self) -> str:
        for ln in self.lines():
            if ln.startswith("# "):
                return ln[2:].strip()
        return self.path.stem


def note_files(root: Path) -> list[Path]:
    base = root / DIR
    if not base.is_dir():
        return []
    return sorted(p for p in base.rglob("*.md") if p.name != INDEX)


def notes(root: Path) -> list[Note]:
    return [Note(p, root) for p in note_files(root)]


def render_index(root: Path) -> str:
    groups: dict[str, list[Note]] = {OPERATOR_GROUP: [], **{label: [] for label in AREAS.values()}, "Unsorted": []}
    for n in notes(root):
        label = OPERATOR_GROUP if n.operator else AREAS.get(str(n.front.get("area")), "Unsorted")
        groups[label].append(n)
    out = [HEADER, "## Index", ""]
    for label, members in groups.items():
        if not members:
            continue
        out += [f"{label}:", ""]
        out += [f"- [{n.title}]({n.rel}): {n.description}" for n in sorted(members, key=lambda n: n.rel)]
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def write_index(root: Path = ROOT) -> bool:
    path = root / DIR / INDEX
    text = render_index(root)
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def _note_problems(n: Note, root: Path) -> list[str]:
    at = f"{DIR}/{n.rel}"
    parts = n.rel.split("/")
    if len(parts) > 2 or (len(parts) == 2 and parts[0] != OPERATOR):
        return [f"{at}: a note stands in {DIR}/ or in {DIR}/{OPERATOR}/, nowhere else"]
    out = []
    if not NAME_RE.match(n.path.stem):
        out.append(f"{at}: the file name is lower case words joined by hyphens")
    if n.front_error:
        return out + [f"{at}: {n.front_error}"]
    if n.front.get("name") != n.path.stem:
        out.append(f"{at}: `name` is {n.front.get('name')!r}, it must be the file name without .md")
    desc = n.front.get("description")
    if not isinstance(desc, str) or not desc.strip():
        out.append(f"{at}: `description` is missing: say when to open the note")
    elif "\n" in desc.strip() or len(desc.strip()) > DESCRIPTION_MAX:
        out.append(f"{at}: `description` is one line of at most {DESCRIPTION_MAX} characters, this one has {len(desc.strip())}")
    if n.type not in TYPES:
        out.append(f"{at}: `type` is {n.type!r}, it must be one of {', '.join(TYPES)}")
    if not n.operator and n.front.get("area") not in AREAS:
        out.append(f"{at}: `area` is {n.front.get('area')!r}, it must be one of {', '.join(AREAS)} "
                   f"(or the note is an order of the operator and belongs to {DIR}/{OPERATOR}/)")
    body = n.lines()
    h1 = [ln for ln in body if ln.startswith("# ")]
    first = next((ln for ln in body if ln.strip()), "")
    if len(h1) != 1 or not first.startswith("# "):
        out.append(f"{at}: the body starts with one `# Title` line and has no second one")
    h2 = [ln[3:].strip() for ln in body if ln.startswith("## ")]
    if not h2:
        out.append(f"{at}: no section. A note has at least one of: {', '.join('## ' + s for s in SECTIONS)}")
    for name in h2:
        if name not in SECTIONS:
            out.append(f"{at}: `## {name}` is no section of a note ({', '.join(SECTIONS)})")
    for name in sorted({x for x in h2 if h2.count(x) > 1}):
        out.append(f"{at}: `## {name}` stands twice")
    if "\u2014" in n.text:
        out.append(f"{at}: an em dash. Write a comma, a colon or two sentences")
    for target in LINK_RE.findall("\n".join(body)):
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
            continue
        if not (n.path.parent / target.split("#")[0]).exists():
            out.append(f"{at}: links to {target}, which does not exist")
    return out


def check(root: Path = ROOT) -> list[str]:
    out: list[str] = []
    base = root / DIR
    if not base.is_dir():
        return [f"{DIR}/ does not exist"]
    for p in sorted(base.rglob("*")):
        if p.is_file() and p.suffix != ".md":
            out.append(f"{p.relative_to(root).as_posix()}: only notes (.md) stand under {DIR}/")
    seen: dict[str, str] = {}
    for n in notes(root):
        out += _note_problems(n, root)
        if n.path.stem in seen:
            out.append(f"{DIR}/{n.rel}: the name also stands at {DIR}/{seen[n.path.stem]}")
        seen[n.path.stem] = n.rel
    index = base / INDEX
    want = render_index(root)
    if not index.is_file():
        out.append(f"{DIR}/{INDEX} is missing: python3 tools/memory.py index")
    elif index.read_text(encoding="utf-8") != want:
        out.append(f"{DIR}/{INDEX} does not match the notes: python3 tools/memory.py index")
    size, count = len(want.encode("utf-8")), want.count("\n")
    if count > INDEX_MAX_LINES or size > INDEX_MAX_BYTES:
        out.append(f"{DIR}/{INDEX} has {count} lines and {size} bytes. A harness loads {INDEX_MAX_LINES} lines or "
                   f"{INDEX_MAX_BYTES} bytes of it: merge notes, or remove what is recorded elsewhere")
    old = root / OLD_DIR
    if old.is_dir():
        for p in sorted(x for x in old.rglob("*") if x.is_file()):
            out.append(f"{p.relative_to(root).as_posix()}: a note in the old place. Move what it says to {DIR}/ "
                       "(python3 tools/memory.py new) and delete the file")
    return out


def new(root: Path, name: str, description: str, kind: str, area: str | None, title: str | None) -> Path:
    if not NAME_RE.match(name):
        raise ValueError(f"{name!r}: a name is lower case words joined by hyphens")
    if kind not in TYPES:
        raise ValueError(f"{kind!r}: the type is one of {', '.join(TYPES)}")
    if area is not None and area not in AREAS:
        raise ValueError(f"{area!r}: the area is one of {', '.join(AREAS)}")
    description = " ".join(description.split())
    if not description or len(description) > DESCRIPTION_MAX:
        raise ValueError(f"the description says when to open the note, in at most {DESCRIPTION_MAX} characters "
                         f"(this one has {len(description)})")
    for p in note_files(root):
        if p.stem == name:
            raise ValueError(f"{p.relative_to(root).as_posix()} exists: add to it, one topic has one note")
    path = root / DIR / (f"{OPERATOR}/{name}.md" if area is None else f"{name}.md")
    front = {"name": name, "description": description, "type": kind}
    if area is not None:
        front["area"] = area
    head = yaml.safe_dump(front, sort_keys=False, allow_unicode=True, width=10_000).strip()
    heading = title or name.replace("-", " ").capitalize()
    if area is None:
        body = ("## Order\n\n<What the operator ordered or decided, with its date, in the operator's words where you have them.>\n\n"
                "## How to apply\n\n- <What a session does because of it.>\n\n"
                "## Recorded elsewhere\n\n- <The record under docs/adr/ that holds the decision and its reasons, when there is one.>\n")
    else:
        body = ("## Rules\n\n- **<What to do, one sentence>.** Why: <the reason, with its date>.\n\n"
                "## Facts\n\n<Dated facts, measurements and recipes a rule rests on. Leave the section out when there are none.>\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{head}\n---\n\n# {heading}\n\n{body}", encoding="utf-8")
    write_index(root)
    return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Project memory (memory/): notes, their index and their check.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new", help="write the frame of a note and the index")
    p.add_argument("name", help="the file name without .md: lower case words joined by hyphens")
    p.add_argument("description", help=f"when to open the note, at most {DESCRIPTION_MAX} characters")
    p.add_argument("--type", required=True, choices=TYPES, dest="kind",
                   help="feedback: how to work. project: work, goals and constraints the code does not show. "
                        "reference: where something is. user: who the operator is")
    where = p.add_mutually_exclusive_group(required=True)
    where.add_argument("--area", choices=tuple(AREAS), help="a lesson for every deployment, and its group in the index")
    where.add_argument("--operator", action="store_true",
                       help="an order or a fact of this deployment: memory/operator/, never sent to another copy")
    p.add_argument("--title", help="the heading of the note (default: the name in words)")
    sub.add_parser("index", help="rewrite memory/MEMORY.md from the notes")
    sub.add_parser("check", help="validate every note and the index, and that the old place is empty")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "new":
            print(new(ROOT, args.name, args.description, args.kind, args.area, args.title).relative_to(ROOT).as_posix())
            return 0
        if args.cmd == "index":
            print("index rewritten" if write_index(ROOT) else "index already matches")
            return 0
        problems = check(ROOT)
    except (OSError, ValueError) as exc:
        print(f"memory: {exc}", file=sys.stderr)
        return 1
    for line in problems:
        print(line)
    print(f"{len(note_files(ROOT))} notes, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
