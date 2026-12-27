#!/usr/bin/env python3
"""Architecture decision records under docs/adr/.

    python3 tools/adr.py new "<title>" [--date YYYY-MM-DD] [--supersedes NNNN | --amends NNNN] [--dir DIR]
    python3 tools/adr.py index [--dir DIR]
    python3 tools/adr.py check [--dir DIR]

`new` copies docs/adr/0000-template.md to the next number, and `--supersedes`
sets the status line of the record it replaces, `--amends` that of a record that
stays in force beside the new one. `index` rewrites the table in
docs/adr/README.md from the records. `check` reads only: numbers run from 0001
without a gap, every section is present and written, a superseded record names
an existing later one, links between records resolve, and the table matches.
tools/test_adr.py runs `check` on the real directories, so the gate enforces it.

`--dir docs/decisions` keeps the records of one deployment apart from the
platform's, with its own numbers. The first `new` there creates the directory
and its README. It uses the template of docs/adr/ unless it holds its own.

The contract is docs/adr/README.md. Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADR_DIR = ROOT / "docs" / "adr"
INSTANCE_DIR = ROOT / "docs" / "decisions"
TEMPLATE = "0000-template.md"
README = "README.md"
START, END = "<!-- adr-index:start -->", "<!-- adr-index:end -->"
SECTIONS = ("Context", "Decision", "Consequences", "Alternatives rejected", "Reopen when", "Links")
FIELDS = ("Status", "Date", "Deciders")

NAME_RE = re.compile(r"^(\d{4})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
TITLE_RE = re.compile(r"^# (\d{4})\. (\S.*)$", re.M)
STATUS_RE = re.compile(r"^(?:proposed|accepted|retired|superseded by (\d{4})|accepted, amended by (\d{4}(?:, \d{4})*))$")
LINK_RE = re.compile(r"\]\(((?:\.\./[\w-]+/)?\d{4}-[^)#\s]+\.md)")
STATUS_LINE_RE = re.compile(r"^- \*\*Status:\*\* .*$", re.M)


INSTANCE_README = f"""# Decision records of this deployment

Decisions that hold for this deployment only. The platform's records and the rules for writing one are in `docs/adr/`.

{START}
{END}
"""


def template_path(adr_dir: Path) -> Path:
    """The directory's own template, else the platform's."""
    own = adr_dir / TEMPLATE
    return own if own.exists() else ADR_DIR / TEMPLATE


def record_files(adr_dir: Path) -> list[Path]:
    """Every record, in number order, without the template."""
    return sorted(p for p in adr_dir.glob("[0-9]*.md") if p.name != TEMPLATE)


def parse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    title = TITLE_RE.search(text)
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    rec = {"path": path, "text": text,
           "number": title.group(1) if title else "",
           "title": title.group(2).strip() if title else "",
           "sections": list(zip((h.strip() for h in parts[1::2]), (b.strip() for b in parts[2::2])))}
    for name in FIELDS:
        m = re.search(rf"^- \*\*{name}:\*\* *(.*)$", parts[0], re.M)
        rec[name.lower()] = m.group(1).strip() if m else ""
    return rec


def _is_date(value: str) -> bool:
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def _template_lines(adr_dir: Path) -> set[str]:
    """The template's own fill-in lines. One left in a record is unwritten text."""
    text = template_path(adr_dir).read_text(encoding="utf-8")
    fixed = ("#", "- **Status:**")
    return {ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith(fixed)}


def render_index(adr_dir: Path) -> str:
    rows = ["| No. | Decision | Status | Date |", "|---|---|---|---|"]
    for path in record_files(adr_dir):
        rec = parse(path)
        title = rec["title"].replace("|", "\\|")
        rows.append(f"| [{path.name[:4]}]({path.name}) | {title} | {rec['status']} | {rec['date']} |")
    return "\n".join(rows)


def _split_readme(adr_dir: Path) -> tuple[str, str, str]:
    path = adr_dir / README
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ValueError(f"{README}: needs one '{START}' line and one '{END}' line after it")
    head, rest = text.split(START)
    body, tail = rest.split(END)
    return head, body, tail


def write_index(adr_dir: Path) -> bool:
    """Rewrite the README's table. True when it changed."""
    head, body, tail = _split_readme(adr_dir)
    new = f"\n{render_index(adr_dir)}\n"
    if new == body:
        return False
    (adr_dir / README).write_text(f"{head}{START}{new}{END}{tail}", encoding="utf-8")
    return True


def check(adr_dir: Path) -> list[str]:
    """Every problem in the directory, one line each."""
    if not adr_dir.is_dir():
        return [f"{adr_dir}: no such directory"]
    if not template_path(adr_dir).exists():
        return [f"{TEMPLATE}: missing"]
    problems: list[str] = []
    unwritten = _template_lines(adr_dir)
    for path in sorted(adr_dir.glob("*.md")):
        if path.name != README and not NAME_RE.match(path.name):
            problems.append(f"{path.name}: the file name is not NNNN-<slug>.md")
    files = [p for p in record_files(adr_dir) if NAME_RE.match(p.name)]
    numbers = [p.name[:4] for p in files]
    for n in sorted({n for n in numbers if numbers.count(n) > 1}):
        problems.append(f"{n}: two records carry this number")
    for i in range(1, max((int(n) for n in numbers), default=0) + 1):
        if f"{i:04d}" not in numbers:
            problems.append(f"{i:04d}: missing, the numbers have a gap")

    for path in files:
        rec, name, own = parse(path), path.name, path.name[:4]
        if rec["number"] != own:
            problems.append(f"{name}: the first heading is not '# {own}. <title>'")
        status = STATUS_RE.match(rec["status"])
        if not status:
            problems.append(f"{name}: status {rec['status']!r} is not proposed, accepted, retired "
                            "'superseded by NNNN' or 'accepted, amended by NNNN'")
        for word, given in (("superseded", status and status.group(1)), ("amended", status and status.group(2))):
            for later in (given or "").split(", "):
                if later and (later not in numbers or later <= own):
                    problems.append(f"{name}: {word} by {later}, which is no later record")
        if not _is_date(rec["date"]):
            problems.append(f"{name}: date {rec['date']!r} is not YYYY-MM-DD")
        if not rec["deciders"]:
            problems.append(f"{name}: no deciders")
        found = [h for h, _ in rec["sections"]]
        if found != list(SECTIONS):
            problems.append(f"{name}: sections are {found}, expected {list(SECTIONS)}")
        for heading, body in rec["sections"]:
            if not body:
                problems.append(f"{name}: section '{heading}' is empty")
        if any(ln.strip() in unwritten for ln in rec["text"].splitlines()):
            problems.append(f"{name}: template text is still in it")
        for target in LINK_RE.findall(rec["text"]):
            if not (adr_dir / target).exists():
                problems.append(f"{name}: links to {target}, which does not exist")

    suffix = "" if adr_dir == ADR_DIR else f" --dir {adr_dir.relative_to(ROOT) if adr_dir.is_relative_to(ROOT) else adr_dir}"
    try:
        if _split_readme(adr_dir)[1].strip() != render_index(adr_dir).strip():
            problems.append(f"{README}: the table does not match the records, run 'python3 tools/adr.py index{suffix}'")
    except ValueError as exc:
        problems.append(str(exc))
    return problems


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if len(slug) > 60:
        slug = slug[:61].rsplit("-", 1)[0]
    return slug


def new(adr_dir: Path, title: str, day: str, supersedes: str | None = None, amends: str | None = None) -> Path:
    """Write the next record from the template and refresh the table."""
    title = " ".join(title.split())
    if not slugify(title):
        raise ValueError("the title needs at least one letter or digit")
    if not _is_date(day):
        raise ValueError(f"date {day!r} is not YYYY-MM-DD")
    files = record_files(adr_dir)
    number = f"{max((int(p.name[:4]) for p in files), default=0) + 1:04d}"
    old = None
    if supersedes or amends:
        old = next((p for p in files if p.name[:4] == (supersedes or amends)), None)
        if old is None:
            raise ValueError(f"no record {supersedes or amends}")
        was = parse(old)["status"]
        if was.split(",")[0] != "accepted":
            raise ValueError(f"{old.name} is not accepted, so nothing {'supersedes' if supersedes else 'amends'} it")
        status = f"superseded by {number}" if supersedes else f"{was}, {number}" if "amended" in was else f"{was}, amended by {number}"
    if adr_dir != ADR_DIR and not (adr_dir / README).exists():
        adr_dir.mkdir(parents=True, exist_ok=True)
        (adr_dir / README).write_text(INSTANCE_README, encoding="utf-8")
    _split_readme(adr_dir)
    text = template_path(adr_dir).read_text(encoding="utf-8")
    text = TITLE_RE.sub(lambda _: f"# {number}. {title}", text, count=1)
    text = re.sub(r"^- \*\*Date:\*\* .*$", f"- **Date:** {day}", text, count=1, flags=re.M)
    path = adr_dir / f"{number}-{slugify(title)}.md"
    path.write_text(text, encoding="utf-8")
    if old is not None:
        old.write_text(STATUS_LINE_RE.sub(f"- **Status:** {status}",
                                              old.read_text(encoding="utf-8"), count=1), encoding="utf-8")
    write_index(adr_dir)
    return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Architecture decision records (docs/adr/).")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--dir", default="docs/adr", metavar="DIR",
                        help="the directory of records, relative to the repository (default: docs/adr)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new", parents=[common], help="write the next record from the template")
    p.add_argument("title")
    p.add_argument("--date", default=datetime.now(timezone.utc).date().isoformat())
    link = p.add_mutually_exclusive_group()
    link.add_argument("--supersedes", metavar="NNNN", help="mark this accepted record superseded by the new one")
    link.add_argument("--amends", metavar="NNNN", help="mark this accepted record amended by the new one: the rest of it stays in force")
    sub.add_parser("index", parents=[common], help="rewrite the README table from the records")
    sub.add_parser("check", parents=[common], help="validate numbering, sections, status and the table")
    args = ap.parse_args(argv)
    adr_dir = ROOT / args.dir
    try:
        if args.cmd == "new":
            print(new(adr_dir, args.title, args.date, args.supersedes, args.amends))
            return 0
        if args.cmd == "index":
            print("index rewritten" if write_index(adr_dir) else "index already matches")
            return 0
        problems = check(adr_dir)
    except (OSError, ValueError) as exc:
        print(f"adr: {exc}", file=sys.stderr)
        return 1
    for line in problems:
        print(line)
    print(f"{len(record_files(adr_dir))} records, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
