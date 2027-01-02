#!/usr/bin/env python3
"""The files of each harness match their neutral sources, and each role's ceiling is the one its definition names.

    python3 tools/test_harness_files.py [-v]

tools/harness_files.py generates CLAUDE.md, .claude/agents/*.md,
.opencode/agents/*.md, the OpenCode sheet and opencode.jsonc from AGENTS.md,
agents/*.md and config/harnesses.yaml, and keeps one line of the plugin
(docs/adr/0090). This suite is the gate's drift check (the gate runs every
suite): a source that changed without `python3 tools/harness_files.py --write`
fails here. It also pins what the generated permissions do, with a model of
OpenCode's documented matching (`*`, `?`, last match wins), because the gate
has no OpenCode binary. What the binary itself does with these files was run
by hand against OpenCode 2.6.7 (harness_files.OPENCODE_VERSION) and has to be
run again when that version changes.

Nothing here reads the organization's values: the bodies are compared with
whatever the profile composed, and a provider's grant is left out where a line
is compared, so the suite passes in a filled copy
(tools/test_filled_profile.py). Offline, stdlib, PyYAML where it is installed.
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import harness_files as h  # noqa: E402

CFG = h.load_config()
# OpenCode's base policy, the rules every agent starts with (https://opencode.ai/docs/permissions/ § Defaults).
BASE = [("*", "*", "allow"), ("read", "*.env", "ask"), ("read", "*.env.*", "ask"), ("read", "*.env.example", "allow")]
DEFINITION = """---
name: toy
description: Toy role: it has a colon, a "quote", a `tick` and a back\\slash.
capabilities: {caps}
---

# Toy

Body with a trailing space \nand a last line without a newline"""


def toy(caps: str, text: str = DEFINITION) -> dict:
    return h.read_role(text.format(caps=caps), "agents/toy.md", CFG)


def front_and_body(text: str) -> tuple[dict, str]:
    """A generated OpenCode agent file, read without the generator: its frontmatter keys and the body."""
    assert text.startswith("---\n"), text[:20]
    end = text.index("\n---\n", 3)
    front: dict = {}
    rules: list[dict] = []
    for line in text[4:end].splitlines():
        if line.lstrip().startswith("#"):
            continue
        m = re.match(r"^  - action: (\".*\")$", line)
        if m:
            rules.append({"action": json.loads(m[1])})
            continue
        m = re.match(r"^    (resource|effect): (.*)$", line)
        if m:
            rules[-1][m[1]] = json.loads(m[2]) if m[2].startswith('"') else m[2]
            continue
        m = re.match(r"^([a-z]+):(?: (.*))?$", line)
        assert m, f"frontmatter line this reader does not know: {line!r}"
        front[m[1]] = json.loads(m[2]) if (m[2] or "").startswith('"') else (m[2] or "")
    front["permissions"] = rules
    try:
        import yaml  # noqa: PLC0415
    except ImportError:
        pass
    else:
        assert yaml.safe_load(text[4:end]) == front, "PyYAML reads the frontmatter differently"
    return front, text[end + 5:]


def claude_front(text: str) -> list[tuple[str, str]]:
    """The frontmatter of a Claude Code definition as its lines, in their order."""
    assert text.startswith("---\n"), text[:20]
    return [tuple(ln.split(": ", 1)) for ln in text[4:text.index("\n---\n", 3)].splitlines()]


def stack(name: str, extra: list | None = None) -> list:
    """The rules OpenCode applies to a sub-agent: its base policy, the global rules of opencode.jsonc, then the
    agent's own. The order `opencode debug agents` printed with 2.6.7."""
    cfg = h.load_jsonc((ROOT / h.CONFIG).read_text(encoding="utf-8"))
    front, _ = front_and_body((ROOT / h.AGENT_DIR / f"{name}.md").read_text(encoding="utf-8"))
    as_tuples = lambda rules: [(r["action"], r["resource"], r["effect"]) for r in rules]  # noqa: E731
    return BASE + as_tuples(cfg["permissions"]) + as_tuples(front["permissions"]) + as_tuples(extra or [])


def copy_layer(tmp: Path) -> Path:
    """The files the tool reads and writes, in a tree of their own, with the tool."""
    for rel in (h.SOURCE_DIR, h.CLAUDE_AGENT_DIR, ".opencode", "prompts"):
        shutil.copytree(ROOT / rel, tmp / rel, ignore=shutil.ignore_patterns("CHANGELOG.md", "node_modules"))
    for rel in (h.CONFIG, h.CLAUDE_FILE, h.PROJECT_FILE, h.HARNESS_CONFIG, "tools/harness_files.py", "tools/compose_prompts.py"):
        (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, tmp / rel)
    return tmp


def run_tool(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(root / "tools/harness_files.py"), *args], cwd=root,
                          capture_output=True, text=True, timeout=60)


def edit(path: Path, change) -> str:
    saved = path.read_text(encoding="utf-8")
    assert change(saved) != saved, f"{path.name}: the test's change does nothing"
    path.write_text(change(saved), encoding="utf-8")
    return saved


def refused(call, *words: str) -> str:
    try:
        call()
    except h.HarnessError as exc:
        assert all(w in str(exc) for w in words), f"{words} not all in: {exc}"
        return str(exc)
    raise AssertionError(f"not refused (expected {words})")


def sources() -> list[dict]:
    return h.read_roles(ROOT, CFG)


# --------------------------------------------------------------------------- everything is in sync

def test_every_generated_file_is_in_sync_with_its_sources():
    ok, messages = h.sync(write=False)
    assert ok, "\n".join(m for m in messages if not m.startswith("in-sync")) + f"\nrun `{h.WRITE_CMD}`"
    want = {h.CLAUDE_FILE, h.INSTRUCTIONS, h.CONFIG, h.PLUGIN}
    want |= {f"{d}/{r}.md" for d in (h.CLAUDE_AGENT_DIR, h.AGENT_DIR) for r in ("cti-research", "cti-verification")}
    assert {m.split(": ", 1)[1] for m in messages} >= want, messages
    assert set(h.expected()) == want - {h.PLUGIN}, "the plugin is written by hand but for one line"


def test_the_composer_knows_the_same_generated_files():
    """tools/upstream_review.py asks compose_prompts.py which file is generated and leaves those out."""
    import compose_prompts as cp  # noqa: PLC0415
    for rel in h.expected():
        assert cp.harness_generated(rel), f"{rel}: generated here and unknown to compose_prompts.harness_generated"
    for rel in (h.PROJECT_FILE, h.HARNESS_CONFIG, h.PLUGIN, "agents/cti-research.md", "prompts/cti-run.md",
                ".claude/settings.json", ".claude/agents/README.txt", ".opencode/plugins/ctipilot.ts"):
        assert not cp.harness_generated(rel), f"{rel}: a source, and compose_prompts calls it generated"
    assert set(cp.AGENT_ROLES) == {f"{h.SOURCE_DIR}/{p.name}" for p in h.sources()}, "the composer writes into the neutral sources"
    assert {rel for rel, _ in cp.TARGETS if not rel.startswith("prompts/")} == set(cp.AGENT_ROLES)
    assert h.PROVIDER_PREFIX == cp.PROVIDER_GRANT and h.PROVIDER_ENTRY_RE.match(cp.provider_grants(
        [{"server": "example-intel", "agents": ["research"]}], "research")[0]), "one spelling of a provider's grant"


# --------------------------------------------------------------------------- the two sheets

def test_the_two_sheets_have_the_same_headings_and_name_every_capability():
    claude, opencode = (h.render_sheet(CFG, x) for x in (h.CLAUDE, h.OPENCODE))
    heads = lambda text: [ln[3:] for ln in text.splitlines() if ln.startswith("## ")]  # noqa: E731
    want = [CFG["sheet"]["tools_heading"], CFG["sheet"]["models_heading"]] + [t["heading"] for t in CFG["topics"]]
    assert heads(claude) == heads(opencode) == want, (heads(claude), heads(opencode))
    assert {t["id"] for t in CFG["topics"]} == {"waiting", "turns", "start", "compaction", "results", "identity", "limits"}
    assert {c["id"] for c in CFG["capabilities"]} == {"read", "write", "edit", "glob", "grep", "shell", "fetch", "search",
                                                      "spawn", "continue", "tasks", "notify"}
    for name, text in ((h.CLAUDE, claude), (h.OPENCODE, opencode)):
        assert text.startswith(f"# Harness sheet: {CFG['harnesses'][name]['name']}\n"), text[:60]
        lines = text.splitlines()
        for cap in CFG["capabilities"]:
            assert sum(ln.startswith(f"- {cap['words']} → ") for ln in lines) == 1, f"{name}: the capability {cap['id']} has no line"
        for role in CFG["model_roles"]:
            assert sum(ln.startswith(f"- {role['words']} → ") for ln in lines) == 1, f"{name}: the model role {role['id']} has no line"
        assert not h.SPLIT_MARK.search(text), "a line the OpenCode plugin would split on"
    # every tool of the table stands in its sheet, and the sheets differ where the harnesses do
    for cap, tool in (("read", "Read"), ("shell", "Bash"), ("fetch", "WebFetch"), ("search", "WebSearch"), ("spawn", "Agent"),
                      ("continue", "SendMessage"), ("tasks", "TodoWrite"), ("notify", "PushNotification")):
        assert CFG["harnesses"][h.CLAUDE]["tools"][cap]["tool"] == tool and f"→ `{tool}`." in claude, cap
    for cap, tool in (("read", "read"), ("shell", "shell"), ("fetch", "webfetch"), ("search", "websearch"), ("spawn", "subagent")):
        assert CFG["harnesses"][h.OPENCODE]["tools"][cap]["tool"] == tool and f"→ `{tool}`." in opencode, cap
    assert CFG["harnesses"][h.OPENCODE]["tools"]["notify"]["tool"] == "" and "- the notify tool → No such tool." in opencode


def test_the_claude_code_sheet_states_what_the_prompts_said_about_the_harness():
    text = h.render_sheet(CFG, h.CLAUDE)
    for fact in ("**Outbound links**", "no outbound links surfaced", "NEVER call it without the outbound-links template",
                 "caches a URL for 15 minutes", "moves a foreground agent to the background after about two minutes",
                 "python3 tools/wait_agents.py <run-id> <name>…", "timeout: 600000", 'stop hook ("commit your work")',
                 "SessionStart", ".claude/hooks/setup-memory.sh", ".claude/hooks/precompact.sh", "400K",
                 "`You are powered by the model named <name>. The exact model ID is <id>.`", "CLAUDE_FRIENDLY_NAME",
                 "CLAUDE_MODEL_ID", "Anthropic Claude (specific model not determined)", "CTIPILOT_MODEL_NAME",
                 "subagent_type: <role>", "25,000 tokens", "`general-purpose`", "omitClaudeMd: true"):
        assert fact in text, f"the Claude Code sheet does not say: {fact}"
    for cmd in re.findall(r"python3 (tools/[a-z_]+\.py)", text):
        assert (ROOT / cmd).is_file(), f"the Claude Code sheet names {cmd}, which does not exist"
    for path in re.findall(r"`(\.claude/[a-z/.-]+\.(?:sh|json))`", text):
        assert (ROOT / path).is_file(), f"the Claude Code sheet names {path}, which does not exist"


def test_the_opencode_sheet_is_short_and_states_the_harness_facts():
    text = (ROOT / h.INSTRUCTIONS).read_text(encoding="utf-8")
    assert text.endswith(h.render_sheet(CFG, h.OPENCODE)) and h.GENERATED_MARK in text.splitlines()[0]
    assert len(text.splitlines()) <= 70 and len(text) <= 6500, "it is read again on every call of every agent"
    assert "\u2014" not in text, "no em dash (.claude/memory/ui-writing-style.md)"
    for fact in ("`subagent`", "`shell`", "timeout: 600000", "python3 tools/wait_agents.py", "<background-result>",
                 "tools/fetch_source.py --run <run-id> search", "work/<run-id>/todo.md", "sessionID", "No such tool",
                 ".claude/memory/", "# Your Model", "CTIPILOT_MODEL_NAME", "CTIPILOT_SUBAGENT_MODEL_NAME",
                 "opencode_worktree_remove", "about 50 KB", "no stop hook", "Hooks do not run", "starts without `AGENTS.md`"):
        assert fact in text, f"{h.INSTRUCTIONS} does not say: {fact}"
    for cmd in re.findall(r"python3 (tools/[a-z_]+\.py)", text):
        assert (ROOT / cmd).is_file(), f"{h.INSTRUCTIONS} names {cmd}, which does not exist"


def test_a_harness_that_lacks_a_capability_a_topic_or_a_model_role_is_refused():
    import compose_prompts as cp  # noqa: PLC0415
    raw = cp.parse_yaml_subset((ROOT / h.HARNESS_CONFIG).read_text(encoding="utf-8"), source=h.HARNESS_CONFIG)
    assert h.validate_config(copy.deepcopy(raw))["harnesses"].keys() == {h.CLAUDE, h.OPENCODE}

    def broken(change, *words: str) -> None:
        doc = copy.deepcopy(raw)
        change(doc)
        refused(lambda: h.validate_config(doc), h.HARNESS_CONFIG, *words)

    by_id = lambda doc, hid: next(x for x in doc["harnesses"] if x["id"] == hid)  # noqa: E731
    for hid in (h.CLAUDE, h.OPENCODE):
        broken(lambda d, hid=hid: by_id(d, hid)["tools"].pop(3), f"harness `{hid}`", "defines no capability `glob`")
        broken(lambda d, hid=hid: by_id(d, hid)["topics"].pop("compaction"), f"harness `{hid}`", "no text for the topic `compaction`")
        broken(lambda d, hid=hid: by_id(d, hid)["topics"].update(limits="  \n"), "no text for the topic `limits`")
        broken(lambda d, hid=hid: by_id(d, hid)["models"].pop(0), "defines no model role `strong`")
        broken(lambda d, hid=hid: by_id(d, hid)["tools"][0].update(tool="", note=""), "capability `read` has no tool and no note")
        broken(lambda d, hid=hid: by_id(d, hid)["tools"].append({"capability": "teleport", "tool": "x", "note": ""}), "`teleport` is no capability")
        broken(lambda d, hid=hid: by_id(d, hid)["topics"].update(weather="sunny"), "`weather` is no topic")
        broken(lambda d, hid=hid: by_id(d, hid)["topics"].update(limits="a\nInstructions from: x"), "the mark the plugin splits on")
    broken(lambda d: d["capabilities"].append({"id": "teleport", "words": "the teleporter"}),
           f"harness `{h.CLAUDE}`", f"harness `{h.OPENCODE}`", "defines no capability `teleport`")
    broken(lambda d: d["topics"].append({"id": "weather", "heading": "Weather"}), "no text for the topic `weather`")
    broken(lambda d: d["harnesses"].pop(1), f"no harness `{h.OPENCODE}`")
    broken(lambda d: d["harnesses"].append({**by_id(d, h.CLAUDE), "id": "other"}), "knows no such harness")
    broken(lambda d: by_id(d, h.CLAUDE)["subagent"]["frontmatter"].update(model="opus"), "pins the model `opus`")
    broken(lambda d: by_id(d, h.CLAUDE)["subagent"].update(provider_grant="mcp__all"), "{server}")
    broken(lambda d: d["neutrality"].update(enforce="yes"), "neutrality.enforce")
    broken(lambda d: d["neutrality"]["names"].append({"id": "bad", "pattern": "(", "what": "x"}), "does not compile")
    broken(lambda d: d["neutrality"]["allow"].append({"pattern": "x", "why": ""}), "`why` is empty")
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        conf = root / h.HARNESS_CONFIG
        before = (root / h.INSTRUCTIONS).read_bytes()
        # the record of `notify` for OpenCode, the last one of its tools
        edit(conf, lambda t: re.sub(r'      - capability: "notify"\n        tool: ""\n        permission: ""\n        note: [^\n]*\n', "", t, count=1))
        for mode in ("--check", "--write", "--sheet opencode", "--names"):
            p = run_tool(root, *mode.split())
            assert p.returncode == 2 and "defines no capability `notify`" in p.stderr, (mode, p.returncode, p.stderr)
        assert (root / h.INSTRUCTIONS).read_bytes() == before, "a refused configuration wrote a file"
        conf.unlink()
        p = run_tool(root, "--check")
        assert p.returncode == 2 and "missing" in p.stderr, p.stderr


# --------------------------------------------------------------------------- CLAUDE.md

def test_claude_md_is_a_note_the_import_of_agents_md_and_the_sheet():
    text = (ROOT / h.CLAUDE_FILE).read_text(encoding="utf-8")
    assert text == h.render_claude_md(CFG)
    lines = text.splitlines()
    assert lines[0].startswith(f"<!-- {h.GENERATED_MARK}") and h.WRITE_CMD in lines[0], lines[0]
    assert lines.count("@AGENTS.md") == 1 and h.IMPORT_LINE == "@AGENTS.md", "exactly one line imports AGENTS.md"
    at = lines.index("@AGENTS.md")
    assert "-->" in lines[at - 2] and lines[at - 1] == "" and lines[at + 1] == "", "the import stands alone, after the note"
    assert "\n".join(lines[at + 2:]) + "\n" == h.render_sheet(CFG, h.CLAUDE), "below the import stands the sheet and nothing else"
    assert not [ln for ln in lines[:at] if ln.startswith("@")] and "```" not in "\n".join(lines[:at + 1])
    # the rules stand in AGENTS.md alone, which both harnesses read
    project = (ROOT / h.PROJECT_FILE).read_text(encoding="utf-8")
    assert len(project) > 5000 and "## Hard rules" in project and "## Hard rules" not in text
    assert h.has_import("a\n@AGENTS.md\nb") and not h.has_import("a\n @AGENTS.md\n`@AGENTS.md`\n@AGENTS.md x\n")


def test_a_claude_md_that_is_not_the_generated_file_fails_the_check():
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        assert run_tool(root, "--check").returncode == 0
        target = root / h.CLAUDE_FILE
        good = target.read_text(encoding="utf-8")
        cases = {
            "the import line is gone": good.replace("\n@AGENTS.md\n", "\n"),
            "the import line is indented": good.replace("\n@AGENTS.md\n", "\n  @AGENTS.md\n"),
            "the import line sits in a code span": good.replace("\n@AGENTS.md\n", "\n`@AGENTS.md`\n"),
            "a full copy of the rules, written by hand": (root / h.PROJECT_FILE).read_text(encoding="utf-8"),
            "a rule added by hand": good + "\n- One more rule.\n",
        }
        for label, text in cases.items():
            target.write_text(text, encoding="utf-8")
            p = run_tool(root, "--check")
            assert p.returncode == 1 and f"drift: {h.CLAUDE_FILE}" in p.stdout, f"{label}: exit {p.returncode}\n{p.stdout}"
            if "import" in label or "full copy" in label:
                assert f"broken: {h.CLAUDE_FILE}: no line that is exactly `@AGENTS.md`" in p.stdout, f"{label}:\n{p.stdout}"
        target.unlink()
        p = run_tool(root, "--check")
        assert p.returncode == 1 and f"drift: {h.CLAUDE_FILE} (missing" in p.stdout, p.stdout
        assert run_tool(root, "--write").returncode == 0 and target.read_text(encoding="utf-8") == good
        # without AGENTS.md there is nothing to import, and no generation repairs that
        (root / h.PROJECT_FILE).unlink()
        for mode in ("--check", "--write"):
            p = run_tool(root, mode)
            assert p.returncode == 1 and f"broken: {h.PROJECT_FILE}: missing" in p.stdout, (mode, p.stdout)


# --------------------------------------------------------------------------- the agent files

def test_both_copies_of_a_definition_come_from_the_one_source():
    names = [p.name for p in h.sources()]
    assert {"cti-research.md", "cti-verification.md"} <= set(names), names
    sheet = h.render_sheet(CFG, h.CLAUDE).encode()
    for name in names:
        src = (ROOT / h.SOURCE_DIR / name).read_bytes()
        body = src[src.index(b"\n---\n", 3) + 5:]
        assert len(body) > 1000 and b"ORG-PROFILE:BEGIN" in body, f"{name}: the composed blocks are part of the body"
        out = (ROOT / h.AGENT_DIR / name).read_bytes()
        assert out.endswith(body), f"{name}: the OpenCode body differs from its definition"
        assert out[:out.index(b"\n---\n", 3) + 5] + body == out, f"{name}: something stands between frontmatter and body"
        claude = (ROOT / h.CLAUDE_AGENT_DIR / name).read_bytes()
        mark = h.claude_sheet_mark(name[:-3]).encode()
        assert claude[claude.index(b"\n---\n", 3) + 5:] == body + b"\n" + mark + b"\n\n" + sheet, \
            f"{name}: the Claude Code copy is the body, the note and the sheet"
        assert claude.count(mark) == 1 and h.GENERATED_MARK.encode() in mark


def test_the_claude_code_frontmatter_is_the_capabilities_in_claude_codes_words():
    sub = CFG["harnesses"][h.CLAUDE]["subagent"]
    assert list(sub["frontmatter"].items()) == [("model", "sonnet"), ("effort", "xhigh"), ("omitClaudeMd", "true")], \
        "what every sub-agent of the cloud routine has had: the alias, never a dated model id"
    assert sub["roles"] == {"cti-research": {"color": "blue"}, "cti-verification": {"color": "red"}}
    want = {"cti-research": "Read, WebFetch, WebSearch, Bash, Write, Edit, Grep, Glob",
            "cti-verification": "Read, WebFetch, WebSearch, Bash, Grep, Glob"}
    for role in sources():
        name = role["role"]
        front = claude_front((ROOT / h.CLAUDE_AGENT_DIR / f"{name}.md").read_text(encoding="utf-8"))
        assert [k for k, _ in front] == ["name", "description", "tools", "model", "effort", "omitClaudeMd", "color"], front
        got = dict(front)
        assert got["name"] == name and got["description"] == role["description"] and len(got["description"]) > 100
        assert (got["model"], got["effort"], got["omitClaudeMd"], got["color"]) == ("sonnet", "xhigh", "true", sub["roles"][name]["color"])
        own = [t for t in got["tools"].split(", ") if not t.startswith("mcp__")]  # an instance's provider adds a grant
        assert ", ".join(own) == want[name], f"{name}: tools: {got['tools']}"
        assert [t for t in got["tools"].split(", ") if t.startswith("mcp__")] == [f"mcp__{s}__*" for s in role["servers"]]
    # the same through the renderer, on a definition of this suite
    text = h.render_claude_agent(toy("read, shell, edit"), CFG)
    assert claude_front(text) == [("name", "toy"), ("description", 'Toy role: it has a colon, a "quote", a `tick` and a back\\slash.'),
                                  ("tools", "Read, Bash, Edit"), ("model", "sonnet"), ("effort", "xhigh"), ("omitClaudeMd", "true")]
    body = text[text.index("\n---\n", 3) + 5:]
    assert body.startswith("\n# Toy\n\nBody with a trailing space \nand a last line without a newline\n\n<!-- GENERATED"), body[:120]
    assert body.endswith(h.render_sheet(CFG, h.CLAUDE))


def test_frontmatter_is_what_opencode_reads():
    for role in sources():
        name = f"{role['role']}.md"
        front, _ = front_and_body((ROOT / h.AGENT_DIR / name).read_text(encoding="utf-8"))
        # A file with a key OpenCode does not know is read as V1 and skipped whole when a V1 key has the wrong type
        # (probe 5), so only these three, and `permissions` makes the file V2.
        assert set(front) == {"description", "mode", "permissions"}, sorted(front)
        assert front["mode"] == "subagent"
        assert front["description"] == role["description"] and len(front["description"]) > 100
        rules = front["permissions"]
        assert rules[0] == {"action": "*", "resource": "*", "effect": "deny"}, rules[0]
        assert all(set(r) == {"action", "resource", "effect"} and r["effect"] in ("allow", "deny") for r in rules)
        text = (ROOT / h.AGENT_DIR / name).read_text(encoding="utf-8")
        assert text.splitlines()[1].startswith(f"# {h.GENERATED_MARK} from agents/"), text[:200]
        assert h.WRITE_CMD in text[:text.index("\ndescription:")]


def test_a_description_with_yaml_syntax_survives():
    text = h.render_opencode_agent(toy("read, shell"), CFG)
    front, body = front_and_body(text)
    assert front["description"] == 'Toy role: it has a colon, a "quote", a `tick` and a back\\slash.', front["description"]
    assert body == "\n# Toy\n\nBody with a trailing space \nand a last line without a newline"
    line = next(ln for ln in DEFINITION.splitlines() if ln.startswith("description: "))
    for written, read in (('"Quoted: \\"it\\" and a # sign"', 'Quoted: "it" and a # sign'), ("'Single: it''s'", "Single: it's")):
        role = toy("read", DEFINITION.replace(line, f"description: {written}"))
        assert front_and_body(h.render_opencode_agent(role, CFG))[0]["description"] == read
        assert ("description", written) in claude_front(h.render_claude_agent(role, CFG)), "Claude Code gets the line as it was written"
    for block in ("|", ">-"):
        refused(lambda: toy("read", DEFINITION.replace(line, f"description: {block}")), "block value")


# --------------------------------------------------------------------------- the ceiling

def test_verifier_has_no_edit_and_research_edits_only_its_work_files():
    v, r = stack("cti-verification"), stack("cti-research")
    for path in ("entries/2026-12-31/x.md", "work/run/findings.S1.yaml", "state/cves_seen.json", "tools/x.py", "AGENTS.md"):
        assert h.effect(v, "edit", path) == "deny", path
    for path in ("work/run/findings.S1.yaml", "work/run/url-liveness.tsv", "work/run/deep/x.md"):
        assert h.effect(r, "edit", path) == "allow", path
    for path in ("entries/2026-12-31/x.md", "runs/2026-12-31/r.md", "state/cves_seen.json", "tools/x.py", "AGENTS.md", "CLAUDE.md",
                 "agents/cti-research.md", ".claude/agents/cti-research.md", ".opencode/agents/cti-research.md", "opencode.jsonc",
                 "config/harnesses.yaml", "workx/a.md"):
        assert h.effect(r, "edit", path) == "deny", path
    for rules in (v, r):
        for action, res in (("read", "entries/x.md"), ("read", ".env"), ("grep", "CVE-"), ("glob", "entries/*.md"),
                            ("webfetch", "https://example.org/a"), ("shell", "python3 tools/fetch_source.py extract 'https://a'"),
                            ("external_directory", "/tmp/x/*")):
            assert h.effect(rules, action, res) == "allow", (action, res)
        # Denied for every resource, so OpenCode takes the tool out of the list.
        for action in ("subagent", "question", "skill", "websearch", "execute", "generate_image", "todowrite", "some_mcp_tool"):
            assert h.effect(rules, action, "*") == "deny" and h.effect(rules, action, "cti-research") == "deny", action


def test_the_ceiling_follows_the_capabilities_line():
    rules = lambda caps: h.subagent_rules(caps, CFG)  # noqa: E731
    assert rules(["read"])[:2] == [("*", "*", "deny"), ("read", "*", "allow")]
    assert ("edit", "work/*", "allow") not in rules(["read", "shell", "grep", "glob", "fetch", "search"])
    for caps in (["read", "write"], ["read", "edit"], ["edit", "write", "read"]):
        assert [r for r in rules(caps) if r[0] == "edit"] == [("edit", "work/*", "allow")], caps
    assert not [r for r in rules(["read"]) if r[0] == "shell"] and ("shell", "*", "allow") in rules(["read", "shell"])
    assert not [r for r in rules(["read", "tasks", "notify"]) if r[0] not in ("*", "read", "external_directory")], \
        "a capability without a tool under OpenCode gives no rule"
    # the generated files say what the definitions' own lines give
    for role in sources():
        front, _ = front_and_body((ROOT / h.AGENT_DIR / f"{role['role']}.md").read_text(encoding="utf-8"))
        want = h.subagent_rules(role["capabilities"], CFG, role["role"])
        assert [(r["action"], r["resource"], r["effect"]) for r in front["permissions"]] == want, role["role"]
    # and a changed line changes both copies
    more = front_and_body(h.render_opencode_agent(toy("read, edit"), CFG))[0]["permissions"]
    less = front_and_body(h.render_opencode_agent(toy("read"), CFG))[0]["permissions"]
    assert {"action": "edit", "resource": "work/*", "effect": "allow"} in more
    assert not [r for r in less if r["action"] == "edit"]
    assert dict(claude_front(h.render_claude_agent(toy("read, edit"), CFG)))["tools"] == "Read, Edit"
    assert dict(claude_front(h.render_claude_agent(toy("read"), CFG)))["tools"] == "Read"


def test_git_commands_that_write_are_refused_and_reads_run():
    for name in ("cti-research", "cti-verification"):
        rules = stack(name)
        own = [r for r in rules[len(rules) - 1 - rules[::-1].index(("*", "*", "deny")):]]
        allow = own.index(("shell", "*", "allow"))
        assert all(n > allow for n, r in enumerate(own) if r[0] == "shell" and r[2] == "deny"), "a deny before the allow never wins"
        for cmd in ("git push", "git push origin HEAD", "git commit -m x", "git commit", "git merge origin/main", "git rebase main",
                    "git reset --hard", "git checkout main", "git checkout -- entries/x.md", "git switch -c x", "git branch -D x",
                    "git branch -m y", "git tag v1", "git add -A", "git rm x", "git mv a b", "git stash", "git restore .",
                    "git clean -fd", "git worktree add ../x", "git -C /repo push", "git -c user.name=x commit -m y",
                    "git --no-pager push", "python3 tools/publish_run.py 2026-12-31T0355Z-intel push", "python3 tools/ci.py merge x"):
            assert h.effect(rules, "shell", cmd) == "deny", (name, cmd)
        for cmd in ("git log --oneline -3", "git show HEAD:entries/x.md", "git diff HEAD -- entries/x.md", "git status",
                    "git status --short", "git ls-tree -r HEAD --name-only", "git --no-pager log -1", "git branch --show-current",
                    "git log -1 --grep pushed", "git rev-parse HEAD", "git blame tools/x.py", "git ls-files entries/",
                    "python3 tools/fetch_source.py --run r cached 'https://a.example/x'",
                    "python3 tools/verify_close.py r iter1", "python3 tools/findings_close.py r S1",
                    'date -u +"%Y-%m-%dT%H:%M:%SZ" | tee work/r/S1.started_at',
                    'echo "$(date -u +%H:%MZ) e1 0" >> work/r/verify.iter1.progress'):
            assert h.effect(rules, "shell", cmd) == "allow", (name, cmd)


def test_matching_is_opencodes():
    assert h.matches("work/*", "work/a/b/c.md") and not h.matches("work/*", "entries/work/a.md")
    assert h.matches("git push *", "git push") and h.matches("git push *", "git push origin") and not h.matches("git push *", "git pushed")
    assert h.matches("*.env", "a/.env") and h.matches("a?c", "abc") and not h.matches("a?c", "ac")
    assert h.effect([], "read", "x") == "ask"
    assert h.effect([("*", "*", "deny"), ("read", "*", "allow"), ("read", "secret/*", "deny")], "read", "secret/a") == "deny"


def test_a_line_that_names_no_capability_stops_the_generation():
    # a tool name of one harness is no capability, and neither is a key that only one harness reads
    for caps, word in (("read, frobnicate", "frobnicate"), ("read, Read", "Read"), ("read, Bash", "Bash"), ("read, webfetch", "webfetch"),
                       ("read, NotebookEdit", "NotebookEdit"), ("read, spawn", "never spawns"), ("read, continue", "never spawns")):
        refused(lambda caps=caps: toy(caps), word, "agents/toy.md")
    for text, word in ((DEFINITION.replace("capabilities: {caps}\n", ""), "no `capabilities:`"),
                       (DEFINITION.replace("capabilities:", "tools:"), "the frontmatter key tools"),
                       (DEFINITION.replace("---\n\n# Toy", "model: sonnet\ncolor: blue\n---\n\n# Toy"), "the frontmatter key model, color"),
                       (DEFINITION.replace("description: Toy", "descr: Toy"), "the frontmatter key descr"),
                       (DEFINITION.replace("description: Toy role: it has a colon, a \"quote\", a `tick` and a back\\slash.\n", ""), "no `description:`"),
                       (DEFINITION.replace("name: toy", "name: other"), "differs from the file name"),
                       ("# no frontmatter\n", "no frontmatter"), ("---\ncapabilities: read\n", "never closes")):
        refused(lambda text=text: toy("read", text), word)
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        (root / h.SOURCE_DIR / "cti-research.md").write_text(DEFINITION.format(caps="read, frobnicate").replace("name: toy", "name: cti-research"),
                                                             encoding="utf-8")
        before = [(root / d / "cti-research.md").read_bytes() for d in (h.AGENT_DIR, h.CLAUDE_AGENT_DIR)]
        for mode in ("--check", "--write"):
            p = run_tool(root, mode)
            assert p.returncode == 2 and "frobnicate" in p.stderr, (mode, p.returncode, p.stderr)
        assert [(root / d / "cti-research.md").read_bytes() for d in (h.AGENT_DIR, h.CLAUDE_AGENT_DIR)] == before, "a failed generation wrote a file"


def test_a_providers_grant_reaches_claude_code_and_gives_no_rule_under_opencode():
    """An intel provider of the profile puts `provider:<server>` on a `capabilities:` line (tools/compose_prompts.py).
    Claude Code needs the tools of that server on the `tools:` line. OpenCode has no such server."""
    plain, granted = toy("read, shell"), toy("read, shell, provider:example-intel, provider:second_intel")
    assert granted["capabilities"] == ["read", "shell"] and granted["servers"] == ["example-intel", "second_intel"]
    assert dict(claude_front(h.render_claude_agent(granted, CFG)))["tools"] == "Read, Bash, mcp__example-intel__*, mcp__second_intel__*"
    assert dict(claude_front(h.render_claude_agent(plain, CFG)))["tools"] == "Read, Bash"
    a, b = h.render_opencode_agent(plain, CFG), h.render_opencode_agent(granted, CFG)
    assert front_and_body(a) == front_and_body(b) and "intel" not in b, "a grant changed what the role gets under OpenCode"
    # the name one harness gives the grant, a single tool of a server, or a word that is no grant: none is a capability
    for caps in ("read, mcp__example-intel__*", "read, mcp__example-intel__search", "read, provider:", "read, provider:a__b", "read, provider:two words"):
        refused(lambda caps=caps: toy(caps), "agents/toy.md")
    refused(lambda: toy("provider:example-intel"), "no `capabilities:`")
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        src = root / h.SOURCE_DIR / "cti-research.md"
        text = src.read_text(encoding="utf-8")
        line = next(ln for ln in text.splitlines() if ln.startswith("capabilities:"))
        src.write_text(text.replace(line, line + ", provider:toy-intel", 1), encoding="utf-8")
        p = run_tool(root, "--check")
        assert p.returncode == 1 and f"drift: {h.CLAUDE_AGENT_DIR}/cti-research.md" in p.stdout, p.stdout
        assert f"drift: {h.AGENT_DIR}/cti-research.md" not in p.stdout, "the grant alone is no drift of the OpenCode copy"
        assert run_tool(root, "--write").returncode == 0
        got = dict(claude_front((root / h.CLAUDE_AGENT_DIR / "cti-research.md").read_text(encoding="utf-8")))["tools"]
        assert got.endswith(", mcp__toy-intel__*"), got
        assert "toy-intel" not in (root / h.AGENT_DIR / "cti-research.md").read_text(encoding="utf-8")
        assert h.websearch_config(root)["agents"].keys() == h.websearch_config()["agents"].keys()


# --------------------------------------------------------------------------- drift

def test_drift_of_each_generated_file_is_found_named_and_repaired():
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        assert run_tool(root, "--check").returncode == 0
        source, conf = root / h.SOURCE_DIR / "cti-verification.md", root / h.HARNESS_CONFIG
        claude, opencode = (root / d / "cti-verification.md" for d in (h.CLAUDE_AGENT_DIR, h.AGENT_DIR))
        both = [f"{d}/cti-verification.md" for d in (h.CLAUDE_AGENT_DIR, h.AGENT_DIR)]
        title = "# CTI Verification Sub-Agent"
        cases = {
            "a generated OpenCode body edited by hand": (opencode, lambda t: t.replace(title, title + "!"), both[1:]),
            "a generated Claude Code body edited by hand": (claude, lambda t: t.replace(title, title + "!"), both[:1]),
            "a tool added to the generated Claude Code definition": (claude, lambda t: t.replace("\ntools: Read,", "\ntools: Edit, Read,", 1), both[:1]),
            "the model pinned by hand in the generated definition": (claude, lambda t: t.replace("\nmodel: sonnet\n", "\nmodel: opus\n", 1), both[:1]),
            "the sheet cut off the generated definition": (claude, lambda t: t[:t.index("<!-- GENERATED")], both[:1]),
            "a permission added by hand": (opencode, lambda t: t.replace("permissions:\n", 'permissions:\n  - action: "edit"\n    resource: "*"\n    effect: allow\n', 1), both[1:]),
            "a definition changed and not regenerated": (source, lambda t: t + "\nOne more rule.\n", both),
            "a capability added to the definition": (source, lambda t: t.replace("capabilities: read,", "capabilities: edit, read,", 1), both),
            "the OpenCode sheet edited by hand": (root / h.INSTRUCTIONS, lambda t: t.replace("about 50 KB", "about 5 KB"), [h.INSTRUCTIONS]),
            "a text of the configuration changed and not regenerated": (conf, lambda t: t.replace("about two minutes", "about three minutes"),
                                                                        [h.CLAUDE_FILE, both[0], f"{h.CLAUDE_AGENT_DIR}/cti-research.md"]),
            "a tool of OpenCode renamed in the configuration": (conf, lambda t: t.replace('tool: "webfetch"', 'tool: "fetchweb"'), [h.INSTRUCTIONS]),
            "a permission of OpenCode renamed in the configuration": (conf, lambda t: t.replace('permission: "webfetch"', 'permission: "fetchweb"'),
                                                                      [h.CONFIG, both[1], f"{h.AGENT_DIR}/cti-research.md"]),
            "the frontmatter default of a sub-agent changed": (conf, lambda t: t.replace('effort: "xhigh"', 'effort: "high"'),
                                                               [both[0], f"{h.CLAUDE_AGENT_DIR}/cti-research.md"]),
            "the OpenCode configuration edited by hand": (root / h.CONFIG, lambda t: t.replace('"25%"', '"5%"'), [h.CONFIG]),
            "the plugin's agent list edited by hand": (root / h.PLUGIN, lambda t: t.replace('"cti-research", ', ""), [h.PLUGIN]),
        }
        for label, (path, change, names) in cases.items():
            saved = edit(path, change)
            p = run_tool(root, "--check")
            assert p.returncode == 1, f"{label}: exit {p.returncode}\n{p.stdout}{p.stderr}"
            found = {ln.split(" ")[1] for ln in p.stdout.splitlines() if ln.startswith("drift: ")}
            assert found == set(names) and h.WRITE_CMD in p.stdout + p.stderr, f"{label}: {sorted(found)}\n{p.stdout}{p.stderr}"
            path.write_text(saved, encoding="utf-8")
        assert run_tool(root, "--check").returncode == 0
        # --write repairs: a changed definition, a deleted file, a changed configuration, a stale file of a definition that is gone
        edit(source, lambda t: t.replace("capabilities: read,", "capabilities: edit, read,", 1) + "\nOne more rule.\n")
        edit(conf, lambda t: t.replace("about two minutes", "about three minutes"))
        for gone in (h.CONFIG, h.CLAUDE_FILE, h.INSTRUCTIONS):
            (root / gone).unlink()
        shutil.copy2(opencode, root / h.AGENT_DIR / "gone.md")
        shutil.copy2(claude, root / h.CLAUDE_AGENT_DIR / "gone.md")
        (root / h.AGENT_DIR / "mine.md").write_text("---\ndescription: by hand\n---\nx\n", encoding="utf-8")
        (root / h.CLAUDE_AGENT_DIR / "mine.md").write_text("---\nname: mine\ndescription: by hand\n---\nx\n", encoding="utf-8")
        assert run_tool(root, "--check").returncode == 1
        p = run_tool(root, "--write")
        for line in ("generated: opencode.jsonc", "generated: CLAUDE.md", f"generated: {h.INSTRUCTIONS}", "removed: .opencode/agents/gone.md",
                     "removed: .claude/agents/gone.md"):
            assert line in p.stdout, f"{line}\n{p.stdout}"
        assert p.returncode == 1 and p.stdout.count("mine.md has no definition") == 2, "a file nobody generated is reported, never deleted"
        (root / h.AGENT_DIR / "mine.md").unlink()
        (root / h.CLAUDE_AGENT_DIR / "mine.md").unlink()
        assert run_tool(root, "--check").returncode == 0
        text = opencode.read_text(encoding="utf-8")
        assert text.endswith("\nOne more rule.\n") and 'resource: "work/*"' in text
        text = claude.read_text(encoding="utf-8")
        assert "\ntools: Edit, Read," in text and "\nOne more rule.\n\n<!-- GENERATED" in text and "about three minutes" in text
        assert "about three minutes" in (root / h.CLAUDE_FILE).read_text(encoding="utf-8")
        # --print gives one file as it must be and writes nothing
        for rel in h.expected(root):
            p = run_tool(root, "--print", rel)
            assert p.returncode == 0 and p.stdout == (root / rel).read_text(encoding="utf-8"), rel
        assert run_tool(root, "--print", h.PLUGIN).returncode == 2
        p = run_tool(root, "--sheet", h.CLAUDE)
        assert p.returncode == 0 and (root / h.CLAUDE_FILE).read_text(encoding="utf-8").endswith(p.stdout)


def test_a_file_that_cannot_be_written_is_said_with_the_way_to_print_it():
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        folder = root / h.CLAUDE_AGENT_DIR
        target = folder / "cti-research.md"
        edit(target, lambda t: t + "x")
        target.chmod(0o444)
        folder.chmod(0o555)
        try:
            if not target.stat().st_uid:
                return  # root writes anyway
            p = run_tool(root, "--write")
            assert p.returncode == 1 and f"broken: {h.CLAUDE_AGENT_DIR}/cti-research.md: cannot write it" in p.stdout, p.stdout
            assert f"--print {h.CLAUDE_AGENT_DIR}/cti-research.md" in p.stdout
        finally:
            folder.chmod(0o755)
            target.chmod(0o644)


def test_compose_prompts_runs_the_check_after_it_composed():
    import compose_prompts as cp  # noqa: PLC0415
    saved = (cp.compose, cp.load_warnings, h.sync, sys.argv)
    seen: list = []

    def run(mode: str, result) -> int | str:
        def fake_sync(write: bool):
            seen.append(("sync", write))
            if isinstance(result, Exception):
                raise result
            return result
        cp.compose = lambda write: (seen.append(("compose", write)), (True, ["in-sync: prompts"]))[1]
        cp.load_warnings = lambda: []
        h.sync = fake_sync
        sys.argv = ["compose_prompts.py", mode, "--quiet"]
        try:
            with contextlib.redirect_stderr(io.StringIO()) as err:
                return cp.main()
        except SystemExit as exc:
            return f"exit {exc.code}: {err.getvalue()}"
    try:
        assert run("--check", (True, ["in-sync: x"])) == 0
        assert seen == [("compose", False), ("sync", False)], "the files are checked after the blocks are composed"
        assert run("--check", (False, ["drift: .claude/agents/cti-research.md"])) == 3, "a drift of a generated file is a drift"
        del seen[:]
        assert run("--write", (True, ["generated: x"])) == 0 and seen == [("compose", True), ("sync", True)]
        out = run("--write", h.HarnessError("agents/toy.md: `capabilities:` names frobnicate"))
        assert str(out).startswith("exit 2") and "frobnicate" in str(out), out
        out = run("--write", (False, ["broken: AGENTS.md: missing"]))
        assert str(out).startswith("exit 2") and "AGENTS.md" in str(out), out
    finally:
        cp.compose, cp.load_warnings, h.sync, sys.argv = saved


def test_the_one_command_composes_and_generates_in_a_copy():
    """`python3 tools/compose_prompts.py --check` fails on a drift of any generated file, and `--write` repairs it."""
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        for rel in ("config/org-profile.yaml", "site/taxonomy.yaml", "site/product_classes.yaml"):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, root / rel)
        shutil.copy2(ROOT / "prompts/CHANGELOG.md", root / "prompts/CHANGELOG.md")
        if (ROOT / "config/instance.yaml").is_file():  # an instance: one block of the audit prompt comes from it
            shutil.copy2(ROOT / "config/instance.yaml", root / "config/instance.yaml")
        run = lambda *a: subprocess.run([sys.executable, str(root / "tools/compose_prompts.py"), *a], cwd=root,  # noqa: E731
                                        capture_output=True, text=True, timeout=120)
        p = run("--check")
        assert p.returncode == 0, p.stdout + p.stderr
        for rel in (h.CLAUDE_FILE, f"{h.CLAUDE_AGENT_DIR}/cti-research.md", f"{h.AGENT_DIR}/cti-verification.md", h.INSTRUCTIONS, h.CONFIG):
            saved = edit(root / rel, lambda t: t + "\n")
            p = run("--check")
            assert p.returncode == 3 and f"drift: {rel}" in p.stdout, f"{rel}: exit {p.returncode}\n{p.stdout}{p.stderr}"
            assert run("--write").returncode == 0 and (root / rel).read_text(encoding="utf-8") == saved, rel
        assert run("--check").returncode == 0


# --------------------------------------------------------------------------- the neutrality check

NEUTRAL = """# Rules

Read the file with the read tool and run a shell call. Spawn the sub-agent `cti-research`.
Memory lives under `.claude/memory/` and the hooks under .claude/hooks/setup-deps.sh (see .claude/rules/x.md, .claude/settings.json).
A branch is `claude/<adjective>-<name>-<id>`. The model may be Anthropic Claude. Read AGENTS.md. Edit the entry, then Read it again.
Run `python3 tools/fetch_source.py search "<query>"` with `timeout: 600000`.
"""
NAMED = {
    "One `Read` per entry, then `Edit`s, `Bash(git log)` and `Agent` calls.": ["tool-in-backticks"] * 4,
    "Use `Write`, `Glob`, `Grep` or `NotebookEdit`.": ["tool-in-backticks"] * 4,
    "Call WebFetch, then WebSearch. Continue with SendMessage. Keep the TodoWrite plan. Send a PushNotification.": ["tool-word"] * 5,
    "An `Agent` call with `subagent_type: cti-research`, which sets omitClaudeMd.": ["call-key", "call-key", "tool-in-backticks"],
    "`CLAUDE.md` says so, and CLAUDE.md § Hard rules too.": ["claude-md"] * 2,
    "Loaded into every Claude Code session. OpenCode and `opencode run` read it too.": ["claude-code", "opencode", "opencode"],
    "See [.claude/agents/](../.claude/agents/cti-research.md) and `.opencode/agents/x.md` and opencode.jsonc.":
        ["claude-dir", "claude-dir", "opencode", "opencode"],
    "Fallback: `CLAUDE_FRIENDLY_NAME` / `CLAUDE_MODEL_ID`, or OPENCODE_CONFIG_CONTENT.": ["harness-variable"] * 3,
    "It fires the stop hook. A stop-hook message is noise. The Stop hook runs.": ["stop-hook"] * 3,
    "Read `.claude/memory/x.md` and `.claude/skills/y.md`.": ["claude-dir"],
}


def test_the_neutrality_check_finds_every_harness_name_and_no_other_word():
    rules = CFG["neutrality"]
    assert h.name_hits(NEUTRAL, rules) == [], h.name_hits(NEUTRAL, rules)
    for line, want in NAMED.items():
        got = h.name_hits(f"# T\n\n{line}\n", rules)
        assert sorted(x["id"] for x in got) == sorted(want), f"{line}\n  {[(x['id'], x['name']) for x in got]}"
        assert all(x["line"] == 3 and x["what"] and x["name"] in line and not x["composed"] for x in got), got
    # every name of the design is in the list, and every exception has its reason
    ids = {n["id"] for n in rules["names"]}
    assert ids == {"tool-in-backticks", "tool-word", "call-key", "claude-md", "claude-code", "opencode", "claude-dir",
                   "harness-variable", "stop-hook"}, sorted(ids)
    assert len(rules["allow"]) == 6 and all(len(a["why"]) > 20 for a in rules["allow"])
    assert rules["files"] == ["AGENTS.md", "prompts/*.md", "agents/*.md"] and rules["skip"] == ["prompts/CHANGELOG.md"]
    # a name inside a composed block is found and marked: its words stand in tools/compose_prompts.py
    text = "a\n<!-- ORG-PROFILE:BEGIN org-data -->\nThey start without `CLAUDE.md`.\n<!-- ORG-PROFILE:END org-data -->\nRead CLAUDE.md.\n"
    got = h.name_hits(text, rules)
    assert [(x["line"], x["composed"]) for x in got] == [(3, True), (5, False)], got
    # an excerpt shows the place, never the whole line
    long = h.name_hits("x " * 200 + "`CLAUDE.md`" + " y" * 200, rules)[0]
    assert len(long["excerpt"]) < 120 and long["excerpt"].startswith("…") and long["excerpt"].endswith("…")


def test_the_neutrality_check_reads_the_three_kinds_of_file_and_the_switch_decides():
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = Path(td)
        for rel in (h.HARNESS_CONFIG, "tools/harness_files.py", "tools/compose_prompts.py"):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, root / rel)
        # the shipped switch is on: the copy starts with it off, and the test turns it on below
        edit(root / h.HARNESS_CONFIG, lambda t: t.replace('  enforce: "true"', '  enforce: "false"'))
        files = {"AGENTS.md": NEUTRAL, "prompts/run.md": NEUTRAL, "prompts/CHANGELOG.md": "## v1\nThe `Agent` call and CLAUDE.md.\n",
                 "agents/toy.md": DEFINITION.format(caps="read") + "\n", "docs/x.md": "Claude Code and OpenCode.\n",
                 "prompts/deep/x.md": "CLAUDE.md\n", "README.md": "Claude Code\n"}
        for rel, text in files.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(text, encoding="utf-8")
        cfg = h.load_config(root)
        assert h.neutral_files(root, cfg["neutrality"]) == ["AGENTS.md", "prompts/run.md", "agents/toy.md"]
        assert h.harness_names(root, cfg) == []
        p = run_tool(root, "--names")
        assert p.returncode == 0 and "0 harness name(s) in 0 file(s)" in p.stdout and "does not look yet" in p.stdout, p.stdout
        (root / "AGENTS.md").write_text(NEUTRAL + "Loaded into every Claude Code session.\n", encoding="utf-8")
        (root / "prompts/run.md").write_text(NEUTRAL + "One `Read`.\n\nThen WebFetch, see `CLAUDE.md`.\n", encoding="utf-8")
        (root / "agents/toy.md").write_text(DEFINITION.format(caps="read") + "\nomitClaudeMd stays out.\n", encoding="utf-8")
        hits = h.harness_names(root, cfg)
        assert [(x["file"], x["line"], x["id"]) for x in hits] == [
            ("AGENTS.md", 7, "claude-code"), ("prompts/run.md", 7, "tool-in-backticks"), ("prompts/run.md", 9, "claude-md"),
            ("prompts/run.md", 9, "tool-word"), ("agents/toy.md", 11, "call-key")], hits
        p = run_tool(root, "--names")
        assert p.returncode == 1 and "AGENTS.md:7: claude-code 'Claude Code': " in p.stdout, p.stdout
        assert "prompts/run.md: 3 (claude-md 1, tool-in-backticks 1, tool-word 1)" in p.stdout and "5 harness name(s) in 3 file(s)" in p.stdout
        quiet = run_tool(root, "--names", "--quiet")
        assert quiet.returncode == 1 and "AGENTS.md:7" not in quiet.stdout and "AGENTS.md: 1 (claude-code 1)" in quiet.stdout
        # off: the gate does not look. on: the same tree fails the check, each hit on a line of its own
        assert h.problems(root, cfg) == [f"{h.PLUGIN}: missing. Without it every sub-agent reads AGENTS.md under OpenCode, "
                                         "and a compaction loses what .claude/hooks/precompact.sh says"]
        conf = root / h.HARNESS_CONFIG
        edit(conf, lambda t: t.replace('  enforce: "false"', '  enforce: "true"'))
        on = h.load_config(root)
        found = [x for x in h.problems(root, on) if "names a harness" in x]
        assert len(found) == 5 and found[0].startswith("AGENTS.md:7: names a harness (the name of a harness): 'Claude Code'"), found
        p = run_tool(root, "--names")
        assert p.returncode == 1 and "the gate refuses these" in p.stdout
        # an exception needs a line in the list, with its reason
        edit(conf, lambda t: t.replace("  allow:\n", '  allow:\n    - pattern: "every Claude Code session"\n      why: "A fixture of the test suite, nothing else."\n'))
        assert len([x for x in h.problems(root, h.load_config(root)) if "names a harness" in x]) == 4


def test_the_real_tree_names_no_harness_once_the_switch_is_on():
    """While `neutrality.enforce` is "false" the texts are still being reworded, and this test only says how many
    names are left. Once it is "true" the check of the first test of this suite refuses each one."""
    hits = h.harness_names()
    if CFG["neutrality"]["enforce"]:
        assert not hits, "\n".join(h.names_report(hits)[:40])
    elif "-v" in sys.argv:
        print(f"       neutrality.enforce is off: {h.names_report(hits, every=False)[-1]}")


# --------------------------------------------------------------------------- the OpenCode configuration and the plugin

def test_the_configuration_holds_no_value_of_a_deployment():
    text = (ROOT / h.CONFIG).read_text(encoding="utf-8")
    doc = h.load_jsonc(text)
    assert set(doc) == h.CONFIG_KEYS and h.config_problems(doc) == []
    assert doc["instructions"] == [h.INSTRUCTIONS] and (ROOT / h.INSTRUCTIONS).is_file()
    assert not re.search(r"\{env:|\{file:|api_?key|base_?url|://(?!opencode\.ai/config\.json)", text, re.I), "an address, a key or a reference"
    assert doc["policies"] == [{"action": "provider.use", "resource": "*", "effect": "deny"},
                               {"action": "provider.use", "resource": "local", "effect": "allow"}], \
        "without a launcher's provider `local` a run finds no model: it never falls back to a hosted one"
    for bad in ({"model": "local/x"}, {"providers": {"local": {"settings": {"baseURL": "http://10.0.0.1:8080/v1"}}}},
                {"small_model": "a/b"}, {"websearch": {"provider": "tavily"}}, {"mcp": {}}, {"agents": {"build": {"model": "a/b"}}},
                {"compaction": {"auto": True, "model": "a/b"}}, {"instructions": ["https://example.org/rules.md"]},
                {"instructions": ["{env:CTIPILOT_RULES}"]}, {"policies": []}):
        assert h.config_problems({**doc, **bad}), f"accepted: {bad}"
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        (root / h.CONFIG).write_text(json.dumps({**doc, "model": "local/x"}), encoding="utf-8")
        p = run_tool(root, "--check")
        assert p.returncode == 1 and "drift: opencode.jsonc" in p.stdout and "value of one deployment" in p.stdout, p.stdout


def test_the_main_agent_gets_what_it_needs_and_no_more():
    main = BASE + [("question", "*", "allow")] + [(r["action"], r["resource"], r["effect"])
                                                 for r in h.load_jsonc((ROOT / h.CONFIG).read_text(encoding="utf-8"))["permissions"]]
    for action, res in (("read", "prompts/cti-run.md"), ("edit", "entries/2026-12-31/x.md"), ("edit", "runs/x.md"), ("grep", "x"),
                        ("glob", "*"), ("webfetch", "https://example.org"), ("shell", "git push origin claude/x"),
                        ("shell", "python3 tools/publish_run.py r push"), ("subagent", "cti-research"),
                        ("subagent", "cti-verification"), ("external_directory", "/tmp/*")):
        assert h.effect(main, action, res) == "allow", (action, res)
    for action, res in (("question", "*"), ("websearch", "x"), ("skill", "opencode"), ("execute", "*"), ("subagent", "general"),
                        ("subagent", "explore"), ("generate_image", "a/b"), ("todowrite", "*")):
        assert h.effect(main, action, res) == "deny", (action, res)
    assert h.actions(h.MAIN_CAPABILITIES, CFG) == ["read", "grep", "glob", "shell", "edit", "webfetch", "websearch", "subagent"]


def test_web_search_is_off_until_a_launcher_adds_its_rules():
    frag = h.websearch_config()
    with_search = [r["role"] for r in sources() if "search" in r["capabilities"]]
    assert sorted(frag["agents"]) == sorted(with_search) and frag["permissions"] and with_search
    for name in with_search:
        assert h.effect(stack(name), "websearch", "CVE-2026-1 exploited") == "deny"
        # a launcher's document is read after the project's, so its rules stand last (OpenCode 2.6.7, run by hand)
        assert h.effect(stack(name, frag["agents"][name]["permissions"]), "websearch", "CVE-2026-1 exploited") == "allow"
        assert h.effect(stack(name, frag["agents"][name]["permissions"]), "edit", "entries/x.md") == "deny"
    assert set(frag) <= {"agents", "permissions"}, "no provider and no key: those are the launcher's"
    p = run_tool(ROOT, "--websearch-config")
    assert p.returncode == 0 and json.loads(p.stdout) == frag


def test_the_plugin_cuts_agents_md_for_the_sub_agents_of_the_definitions():
    text = (ROOT / h.PLUGIN).read_text(encoding="utf-8")
    assert h.PLUGIN_LINE.findall(text) == [h.plugin_line(h.omit_ids())], "run `python3 tools/harness_files.py --write`"
    assert {"cti-research", "cti-verification"} <= set(h.omit_ids()), "both sub-agents start without the project file, in both harnesses"
    files = re.search(r"^const PROJECT_FILES = new Set<string>\(\[([^\]]*)\]\)$", text, re.M)
    assert files and json.loads(f"[{files[1]}]")[0] == h.PROJECT_FILE, "the file OpenCode reads as the project's instructions is the one it cuts"
    assert "PROJECT_FILES.has(" in text and "OMIT_CLAUDE_MD" not in text
    assert "experimental" in text.lower() and h.OPENCODE_VERSION in text, "the hook rests on a field upstream calls experimental"
    script = re.search(r'const PRECOMPACT = "([^"]+)"', text)
    assert script and (ROOT / script[1]).is_file(), "the compaction hook runs the PreCompact script, so its text exists once"
    settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
    assert script[1] in json.dumps(settings["hooks"]["PreCompact"]), "the same script Claude Code runs"
    imports = re.findall(r'^import .* from "([^"]+)"$', text, re.M)
    assert imports and all(i == "@opencode/plugin" or i.startswith("node:") for i in imports), f"no npm dependency: {imports}"
    assert "catch" in text and "Instructions from: " in text
    # a role that Claude Code would give CLAUDE.md gets AGENTS.md under OpenCode as well
    cfg = copy.deepcopy(CFG)
    cfg["harnesses"][h.CLAUDE]["subagent"]["roles"]["cti-research"]["omitClaudeMd"] = "false"
    assert h.omit_ids(ROOT, cfg) == ["cti-verification"]


def test_agents_md_exists_and_no_file_is_one_the_plugin_would_split_wrong():
    assert (ROOT / h.PROJECT_FILE).is_file(), "AGENTS.md is the one project instruction file"
    assert h.problems() == [], h.problems()
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        with (root / h.PROJECT_FILE).open("a", encoding="utf-8") as f:
            f.write("\nInstructions from: somewhere\n")
        (root / h.PLUGIN).unlink()
        found = " | ".join(h.problems(root))
        assert "AGENTS.md: a line starts with" in found and "ctipilot.ts: missing" in found, found
        p = run_tool(root, "--check")
        assert p.returncode == 1 and "broken: AGENTS.md" in p.stdout, p.stdout


def test_claude_code_reads_nothing_of_the_opencode_layer():
    """The layer lives where Claude Code does not look, and nothing of Claude Code's points at it."""
    for src in h.sources():
        assert ".opencode" not in src.read_text(encoding="utf-8"), f"{src.name} names the OpenCode layer"
    settings = (ROOT / ".claude/settings.json").read_text(encoding="utf-8")
    assert "opencode" not in settings.lower()
    # .claude/worktrees/ holds whole copies of the repo for other sessions. Git ignores it, and it is not what this session reads.
    found = [p for p in (ROOT / ".claude").glob("**/*opencode*") if "worktrees" not in p.relative_to(ROOT / ".claude").parts[:1]]
    assert not found, f"nothing of the layer under .claude/: {found[:3]}"


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            if "-v" in sys.argv:
                print(f"  ok   {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
