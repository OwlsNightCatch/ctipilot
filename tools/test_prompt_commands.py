#!/usr/bin/env python3
"""Every tool command the prompts give an agent parses with the real tool.

    python3 tools/test_prompt_commands.py [-v]

The prompts, the agent definitions, AGENTS.md, the README files and the
documentation under docs/ quote more than a hundred `python3 tools/<tool>.py …`
commands. A renamed flag, a dropped subcommand or a new required argument turns
one of them into a failed turn in an unattended fire, and nothing used to check
them. This test captures each tool's own argparse parser (it stops `main()` at
the first `parse_args`, so no tool does any work) and makes it parse every command
found in fenced blocks and inline code, with placeholders replaced by
stand-ins. Documentation shorthand is expanded rather than skipped:
`[optional]` groups are included, each alternative of `{a | b}` is checked
on its own, and ellipses are dropped. A bridge recipe named without its
prefix (`msrc triage <tag>`) is parsed as a `fetch_source.py` command that
may elide arguments. The `health_cmd` argv of every source record is parsed
the same way. Offline and stdlib-only.
"""
from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import re
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ["prompts/cti-run.md", "prompts/quality-audit.md", "prompts/verification.md",
           "prompts/check-run-fixes.md", "prompts/entry-template.md",
           "agents/cti-research.md", "agents/cti-verification.md", "AGENTS.md",
           "CLAUDE.md", ".opencode/instructions/harness.md",  # generated: the commands of the harness sheets
           "prompts/research-missions.md", "docs/operating.md",
           "prompts/platform-review.md", "prompts/computed-advisory.md",
           "prompts/architecture-challenge.md", "prompts/rule-admitted.md"]
# The documentation quotes commands for people. A bare tool name is a mention there.
DOCS = [p for p in sorted([*(str(f.relative_to(ROOT)) for f in (ROOT / "docs").glob("*.md")), "README.md",
                           *(str(f.relative_to(ROOT)) for f in ROOT.glob("*/README.md"))]) if p not in SOURCES]

# A command runs to the end of its code span or line, or to a shell operator.
# `\|` is the escaped alternation of a Markdown table cell, not a pipe.
_CMD_RE = re.compile(r"python3 tools/([a-z_]+)\.py((?:\\\||[^`\n|>;&])*)")
_PH_RE = re.compile(r"<([^<>\n]{1,60})>")
_ALT_RE = re.compile(r"\{([^{}]*\|[^{}]*)\}")


class _Captured(Exception):
    def __init__(self, parser: argparse.ArgumentParser):
        super().__init__("parser captured")
        self.parser = parser


def tool_parser(tool: str) -> argparse.ArgumentParser | None:
    """Run the tool's main() until it asks argparse to parse, and keep the parser."""
    spec = importlib.util.spec_from_file_location(f"prompt_lint_{tool}", ROOT / "tools" / f"{tool}.py")
    mod = importlib.util.module_from_spec(spec)
    saved = (argparse.ArgumentParser.parse_args, argparse.ArgumentParser.parse_known_args, sys.argv)

    def grab(self, *_a, **_k):
        raise _Captured(self)

    argparse.ArgumentParser.parse_args = grab
    argparse.ArgumentParser.parse_known_args = grab
    sys.argv = [f"{tool}.py"]
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            spec.loader.exec_module(mod)
            try:
                mod.main()
            except TypeError:
                mod.main([])
    except _Captured as c:
        return c.parser
    except BaseException:  # noqa: BLE001 (a tool that never reaches argparse is reported)
        return None
    finally:
        argparse.ArgumentParser.parse_args, argparse.ArgumentParser.parse_known_args, sys.argv = saved
    return None


def _stand_in(name: str) -> str:
    n = name.lower()
    if "run" in n and "id" in n or n in ("run_id", "cache-id", "cache_id"):
        return "2026-12-03T0355Z-intel"
    if "url" in n:
        return "https://example.com/a"
    if "now" in n or "started" in n:
        return "2026-12-03T03:55:00Z"
    if any(k in n for k in ("date", "yyyy", "start", "since")):
        return "2026-12-01"
    if any(k in n for k in ("hours", "days")) or re.fullmatch(r"n|k|\d+", n):
        return "3"
    return "x"


def expand(raw: str) -> list[str]:
    """The literal commands a shorthand stands for."""
    raw = raw.replace("${", "$").replace("}/", "/")
    raw = re.sub(r"\$([A-Za-z_]+)\}", r"$\1", raw)
    raw = raw.split("-->")[0]
    m = _ALT_RE.search(raw)
    if m:
        out = []
        for alt in re.split(r"\\\||\|", m.group(1)):
            alt = alt.strip()
            if alt and alt not in ("…", "..."):
                out += expand(raw[:m.start()] + alt + raw[m.end():])
        return out
    raw = re.sub(r"(?<=\S)\[([^\[\]]*)\]", r"\1", raw)  # attached suffix: `<id>[,<id>…]`
    raw = raw.replace("[", " ").replace("]", " ").replace("…", "").replace("...", "")
    if "\\|" in raw or "|" in raw:  # an alternation without braces: `first\|post-fix`
        raw = re.split(r"\\\||\|", raw)[0]
    return [" ".join(raw.split())]


_FS_SUBCOMMANDS: list[str] = []


def fetch_source_subcommands() -> list[str]:
    """The bridge fetcher's subcommand names, read from its own parser once."""
    if not _FS_SUBCOMMANDS:
        parser = tool_parser("fetch_source")
        for action in (parser._actions if parser else []):
            if isinstance(action, argparse._SubParsersAction):
                _FS_SUBCOMMANDS.extend(action.choices)
    return _FS_SUBCOMMANDS


def bare_recipe_spans(prose: str, subcommands: list[str]) -> list[str]:
    """Inline code that names a bridge recipe without the `python3
    tools/fetch_source.py` prefix (`msrc triage <tag>`, `oracle triage
    <YYYY-Mon>`): the research definition lists about ninety this way, and
    a renamed subcommand or flag there misleads an agent as surely as in a
    full command. One word alone (`extract`) names a recipe in
    prose and is no command, and `[word]` is a placeholder."""
    out = []
    for span in re.findall(r"`([^`\n]+)`", prose):
        words = span.split()
        if "python3 tools/" in span or len(words) < 2 or words[0] not in subcommands:
            continue
        out.append(re.sub(r"\[([a-z][a-z_-]*)\]", r"PH:\1", span))
    return out


def composed_only() -> list[tuple[str, str]]:
    """(name, text) of prompt text that the composer writes only for some
    configurations, so the files here may not hold it."""
    sys.path.insert(0, str(ROOT / "tools"))
    import compose_prompts  # noqa: PLC0415
    return [("prompts/quality-audit.md (with an upstream named)",
             compose_prompts.render_upstream_review({"url": "https://upstream.example/platform.git", "branch": "main"}))]


def commands() -> list[tuple[str, str, str, bool]]:
    """(source file, tool, argument string, partial) for every command,
    deduplicated. A partial command elides its remaining arguments, so a
    missing required argument is not a defect there; a wrong flag or
    subcommand still is."""
    found, seen = [], set()
    for rel, text in [*((rel, (ROOT / rel).read_text(encoding="utf-8")) for rel in SOURCES + DOCS), *composed_only()]:
        text = text.replace("-->", " ")
        # `<a|b|c>` names a choice of literals: check the first one.
        text = _PH_RE.sub(lambda m: re.split(r"\\?\|", m.group(1))[0].strip() if "|" in m.group(1)
                          else "PH:" + re.sub(r"[^A-Za-z0-9_-]", "_", m.group(1)), text)
        spans, block, prose = [], None, []
        for line in text.splitlines():
            if line.strip().startswith("```"):
                if block is None:
                    block = []
                else:
                    spans.append("\n".join(block).replace("\\\n", " "))
                    block = None
            elif block is not None:
                block.append(re.sub(r"\s+#\s.*$", "", line))  # shell comments are not arguments
            else:
                prose.append(line)
        spans += re.findall(r"`([^`\n]*python3 tools/[^`\n]*)`", "\n".join(prose))
        for span in bare_recipe_spans("\n".join(prose), fetch_source_subcommands()):
            for cmd in expand(span):
                if ("fetch_source", cmd) not in seen:
                    seen.add(("fetch_source", cmd))
                    found.append((rel, "fetch_source", cmd, True))
        for span in spans:
            for m in _CMD_RE.finditer(span):
                tool, args = m.group(1), _inside_substitution(m.group(2)).strip()
                if tool.startswith("test_") or "PH:subcommand" in args:
                    continue
                # A trailing ellipsis means "and the rest of the arguments".
                partial = args.endswith(("…", "...", "…}", "...}")) or " … " in args \
                    or (rel in DOCS and not args)
                for cmd in expand(args):
                    if (tool, cmd) not in seen:
                        seen.add((tool, cmd))
                        found.append((rel, tool, cmd, partial))
    return found


def _inside_substitution(args: str) -> str:
    """The arguments up to the bracket that closes a `$(...)` the command stands in:
    `REF=$(python3 tools/ci.py config --ref)` calls the tool with `config --ref`."""
    depth = 0
    for i, ch in enumerate(args):
        if ch == "(":
            depth += 1
        elif ch == ")":
            if depth == 0:
                return args[:i]
            depth -= 1
    return args


def tokens(cmd: str) -> tuple[list[str], set[int]]:
    """Argument tokens with stand-ins for placeholders, and the stand-ins' positions."""
    toks = shlex.split(cmd.replace("$(", " "), posix=True)
    out, stand = [], set()
    for t in toks:
        if "PH:" in t and not t.startswith("PH:"):  # `<id>,<id>` and other joined placeholders
            out.append(re.sub(r"PH:[A-Za-z0-9_-]+", "x", t))
            stand.add(len(out) - 1)
        elif t.startswith("PH:") or t.startswith("$"):
            out.append(_stand_in(t[3:] if t.startswith("PH:") else t[1:]))
            stand.add(len(out) - 1)
        elif re.fullmatch(r"[A-Z]{1,3}", t):
            out.append("3")
            stand.add(len(out) - 1)
        else:
            out.append(t)
    return out, stand


# argparse quotes the listed choices or not, depending on the Python version
_BAD_VALUE_RE = re.compile(r"invalid (?:choice|int value|float value): '([^']*)'(?: \(choose from '?([^',)]*))?")


def parse(parser: argparse.ArgumentParser, toks: list[str], stand: set[int]) -> str | None:
    """None when the tokens parse. A stand-in the parser rejects for its type
    or choices is swapped for an acceptable value (a placeholder only says
    "some value here"), a literal token never is."""
    toks = list(toks)
    for _ in range(8):
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                parser.parse_args(toks)
            return None
        except SystemExit as exc:
            if not exc.code:
                return None
            msg = (err.getvalue().strip().splitlines() or [f"exit {exc.code}"])[-1]
        m = _BAD_VALUE_RE.search(msg)
        hit = [i for i in sorted(stand) if m and toks[i] == m.group(1)]
        if not hit:
            return msg
        toks[hit[0]] = m.group(2) if m.group(2) else "3"
        stand.discard(hit[0])
    return msg


def check() -> tuple[int, list[str]]:
    parsers: dict[str, argparse.ArgumentParser | None] = {}
    problems = []
    cmds = commands()
    for rel, tool, cmd, partial in cmds:
        if not (ROOT / "tools" / f"{tool}.py").is_file():
            problems.append(f"{rel}: tools/{tool}.py does not exist ({cmd!r})")
            continue
        if tool not in parsers:
            parsers[tool] = tool_parser(tool)
        parser = parsers[tool]
        if parser is None:
            problems.append(f"{rel}: tools/{tool}.py never reached argparse, cannot check {cmd!r}")
            continue
        try:
            msg = parse(parser, *tokens(cmd))
        except ValueError as exc:
            msg = f"unparseable: {exc}"
        if msg and not (partial and "arguments are required" in msg):
            problems.append(f"{rel}: python3 tools/{tool}.py {cmd}\n      {msg}")
    return len(cmds), problems


# The files agents read. Release history belongs in prompts/CHANGELOG.md, and
# a tag such as "(v4.88)" in them is text every fire re-reads for nothing.
VERSION_TAG_LINT = True
VERSION_TAG_FILES = ["prompts/cti-run.md", "prompts/quality-audit.md", "prompts/verification.md",
                     "prompts/computed-advisory.md",
                     "agents/cti-research.md", "agents/cti-verification.md", "CLAUDE.md"]
VERSION_TAG_CEILING = {"AGENTS.md": 0}
_VERSION_TAG_RE = re.compile(r"(?<![A-Za-z0-9.])(?<!CVSS )(?<!CVSS:)v[34]\.\d{1,3}\b(?!\.\d)")


def version_tags(text: str) -> list[str]:
    """`<line>: <tag in its context>` for each release tag, the banner left out."""
    return [f"{n}: {line[max(0, m.start() - 40):m.end() + 20].strip()}"
            for n, line in enumerate(text.splitlines(), 1) if not line.startswith("> **Prompt version:**")
            for m in _VERSION_TAG_RE.finditer(line)]


def test_no_release_tag_in_the_files_agents_read():
    banner = "# T\n\n> **Prompt version:** v4.156: bump in `prompts/CHANGELOG.md`.\n"
    assert version_tags(banner + "Score (CVSS v4.0) and nginx v4.12.3 and `libv4.8` stay.") == []
    hits = version_tags(banner + "One rule (v4.88) and v3.21: another.")
    assert len(hits) == 2 and hits[0].startswith("4: One rule (v4.88)"), hits
    if VERSION_TAG_LINT:
        bad = [f"{rel}:{h}" for rel in VERSION_TAG_FILES
               for h in version_tags((ROOT / rel).read_text(encoding="utf-8"))]
        assert not bad, "release tags belong in prompts/CHANGELOG.md:\n  " + "\n  ".join(bad)


def test_a_file_on_its_way_to_no_tags_gains_none():
    """`AGENTS.md` follows the same rule. Its count may only fall: lower the
    ceiling with each trim, and move the file to VERSION_TAG_FILES at 0."""
    for rel, ceiling in VERSION_TAG_CEILING.items():
        hits = version_tags((ROOT / rel).read_text(encoding="utf-8"))
        assert len(hits) <= ceiling, f"{rel}: {len(hits)} release tags, at most {ceiling}: they belong in prompts/CHANGELOG.md"


def test_every_prompt_command_parses():
    n, problems = check()
    assert n >= 60, f"only {n} commands found: the extractor stopped matching the prompts"
    assert not problems, "\n  " + "\n  ".join(problems)


def test_every_source_health_cmd_parses():
    """`health_cmd` in sources/sources.json is fetch_source.py argv the health
    check runs as is: a global flag after the subcommand fails every sweep."""
    import json  # noqa: PLC0415
    parser = tool_parser("fetch_source")
    assert parser is not None
    bad = []
    for rec in json.loads((ROOT / "sources" / "sources.json").read_text(encoding="utf-8"))["sources"]:
        argv = rec.get("health_cmd")
        if not argv:
            continue
        msg = parse(parser, [str(a) for a in argv], set())
        if msg:
            bad.append(f"{rec['id']}: {argv}\n      {msg}")
    assert not bad, "\n  " + "\n  ".join(bad)


def test_expand_shorthand():
    assert expand("{--check \\| --update [--version X.Y] \\| --selftest}") == [
        "--check", "--update --version X.Y", "--selftest"]
    assert expand("--run PH:run-id [--max-chars N] [--fresh] {extract PH:URL \\| cisa-kev \\| …}") == [
        "--run PH:run-id --max-chars N --fresh extract PH:URL", "--run PH:run-id --max-chars N --fresh cisa-kev"]
    assert expand('--out "work/${RUN_ID}/state-summary.json"') == ['--out "work/$RUN_ID/state-summary.json"']
    assert expand("--lookup T…") == ["--lookup T"]
    assert expand("--only PH:id[,PH:id…]") == ["--only PH:id,PH:id"]


def test_bare_recipe_spans_are_checked():
    subs = fetch_source_subcommands()
    assert "oracle" in subs and "msrc" in subs, subs
    prose = ("Use `oracle triage PH:tag` and `msrc traige 2026-Dec`, never `extract` alone, "
             "`sitemap PH:url [count] --prefix PH:p`, and `python3 tools/fetch_source.py url PH:URL`.")
    spans = bare_recipe_spans(prose, subs)
    assert spans == ["oracle triage PH:tag", "msrc traige 2026-Dec", "sitemap PH:url PH:count --prefix PH:p"], spans
    parser = tool_parser("fetch_source")
    assert parse(parser, *tokens(spans[0])) is None
    assert "invalid choice" in parse(parser, *tokens(spans[1]))
    assert parse(parser, *tokens(spans[2])) is None


def test_the_first_choice_is_read_quoted_or_not():
    for listed in ("'first', 'post-fix'", "first, post-fix", "'first'", "first"):
        m = _BAD_VALUE_RE.search(f"x.py: error: argument --role: invalid choice: '3' (choose from {listed})")
        assert m and m.groups() == ("3", "first"), (listed, m and m.groups())
    m = _BAD_VALUE_RE.search("x.py: error: argument -n: invalid int value: 'x'")
    assert m and m.groups() == ("x", None), m


def test_a_broken_command_is_reported():
    saved = commands
    try:
        globals()["commands"] = lambda: [("x.md", "coverage_lookup", "chekc PH:run-id", False),
                                         ("x.md", "no_such_tool", "", False),
                                         ("x.md", "coverage_lookup", "check", True)]
        _, problems = check()
    finally:
        globals()["commands"] = saved
    assert len(problems) == 2 and "invalid choice" in problems[0] and "does not exist" in problems[1], problems


def main() -> int:
    if "-v" in sys.argv:
        for rel, tool, cmd, partial in commands():
            print(f"{rel}: {tool} {cmd}" + ("  (partial)" if partial else ""))
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
