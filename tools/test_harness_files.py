#!/usr/bin/env python3
"""The OpenCode layer matches its single sources, and its ceiling is the one the definitions name.

    python3 tools/test_harness_files.py [-v]

tools/harness_files.py generates .opencode/agents/*.md and opencode.jsonc from
.claude/agents/*.md, keeps one line of the plugin, and checks the tool-name
map. This suite is the gate's drift check (the gate runs every suite): a
definition that changed without `python3 tools/harness_files.py --write` fails
here. It also pins what the generated permissions do, with a model of
OpenCode's documented matching (`*`, `?`, last match wins), because the gate
has no OpenCode binary. What the binary itself does with these files was run
by hand against OpenCode 2.6.7 (harness_files.OPENCODE_VERSION) and has to be
run again when that version changes.

Nothing here reads the organization's values: the bodies are compared with
whatever the profile composed, so the suite passes in a filled copy
(tools/test_filled_profile.py). Offline, stdlib, PyYAML where it is installed.
"""
from __future__ import annotations

import contextlib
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

# OpenCode's base policy, the rules every agent starts with (https://opencode.ai/docs/permissions/ § Defaults).
BASE = [("*", "*", "allow"), ("read", "*.env", "ask"), ("read", "*.env.*", "ask"), ("read", "*.env.example", "allow")]
DEFINITION = """---
name: toy
description: Toy role: it has a colon, a "quote", a `tick` and a back\\slash.
tools: {tools}
model: sonnet
effort: xhigh
omitClaudeMd: true
color: blue
---

# Toy

Body with a trailing space \nand a last line without a newline"""


def front_and_body(text: str) -> tuple[dict, str]:
    """A generated agent file, read without the generator: its frontmatter keys and the body."""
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


def stack(name: str, extra: list | None = None) -> list:
    """The rules OpenCode applies to a sub-agent: its base policy, the global rules of opencode.jsonc, then the
    agent's own. The order `opencode debug agents` printed with 2.6.7."""
    cfg = h.load_jsonc((ROOT / h.CONFIG).read_text(encoding="utf-8"))
    front, _ = front_and_body((ROOT / h.AGENT_DIR / f"{name}.md").read_text(encoding="utf-8"))
    as_tuples = lambda rules: [(r["action"], r["resource"], r["effect"]) for r in rules]  # noqa: E731
    return BASE + as_tuples(cfg["permissions"]) + as_tuples(front["permissions"]) + as_tuples(extra or [])


def copy_layer(tmp: Path) -> Path:
    """The files the tool reads and writes, in a tree of their own, with the tool."""
    for rel in (h.SOURCE_DIR, ".opencode", "prompts"):
        shutil.copytree(ROOT / rel, tmp / rel, ignore=shutil.ignore_patterns("CHANGELOG.md", "node_modules"))
    for rel in (h.CONFIG, "CLAUDE.md", "tools/harness_files.py"):
        (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, tmp / rel)
    return tmp


def run_tool(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(root / "tools/harness_files.py"), *args], cwd=root,
                          capture_output=True, text=True, timeout=60)


# --------------------------------------------------------------------------- the generated agent files

def test_the_layer_is_in_sync_with_its_sources():
    ok, messages = h.sync(write=False)
    assert ok, "\n".join(m for m in messages if not m.startswith("in-sync")) + f"\nrun `{h.WRITE_CMD}`"
    assert {m.split(": ", 1)[1] for m in messages} >= {f"{h.AGENT_DIR}/cti-research.md", f"{h.AGENT_DIR}/cti-verification.md",
                                                       h.CONFIG, h.PLUGIN}, messages


def test_body_is_the_definition_byte_for_byte():
    names = [p.name for p in h.sources()]
    assert {"cti-research.md", "cti-verification.md"} <= set(names), names
    for name in names:
        src = (ROOT / h.SOURCE_DIR / name).read_bytes()
        out = (ROOT / h.AGENT_DIR / name).read_bytes()
        body = src[src.index(b"\n---\n", 3) + 5:]
        assert len(body) > 1000 and out.endswith(body), f"{name}: the body differs from its definition"
        assert out[:out.index(b"\n---\n", 3) + 5] + body == out, f"{name}: something stands between frontmatter and body"
        assert b"ORG-PROFILE:BEGIN" in body, f"{name}: the composed blocks are part of the body"


def test_frontmatter_is_what_opencode_reads():
    for src in h.sources():
        claude, _ = h.split_definition(src.read_text(encoding="utf-8"), src.name)
        front, _ = front_and_body((ROOT / h.AGENT_DIR / src.name).read_text(encoding="utf-8"))
        # A file with a key OpenCode does not know is read as V1 and skipped whole when a V1 key has the wrong type
        # (probe 5), so only these three, and `permissions` makes the file V2.
        assert set(front) == {"description", "mode", "permissions"}, sorted(front)
        assert front["mode"] == "subagent"
        assert front["description"] == claude["description"] and len(front["description"]) > 100
        rules = front["permissions"]
        assert rules[0] == {"action": "*", "resource": "*", "effect": "deny"}, rules[0]
        assert all(set(r) == {"action", "resource", "effect"} and r["effect"] in ("allow", "deny") for r in rules)
        text = (ROOT / h.AGENT_DIR / src.name).read_text(encoding="utf-8")
        assert text.splitlines()[1].startswith("# GENERATED by tools/harness_files.py from .claude/agents/"), text[:200]
        assert h.WRITE_CMD in text[:text.index("\ndescription:")]


def test_a_description_with_yaml_syntax_survives():
    text = h.render_agent(DEFINITION.format(tools="Read, Bash"), "toy.md")
    front, body = front_and_body(text)
    assert front["description"] == 'Toy role: it has a colon, a "quote", a `tick` and a back\\slash.', front["description"]
    assert body == "\n# Toy\n\nBody with a trailing space \nand a last line without a newline"
    line = next(ln for ln in DEFINITION.splitlines() if ln.startswith("description: "))
    for written, read in (('"Quoted: \\"it\\" and a # sign"', 'Quoted: "it" and a # sign'), ("'Single: it''s'", "Single: it's")):
        out = h.render_agent(DEFINITION.format(tools="Read").replace(line, f"description: {written}"), "toy.md")
        assert front_and_body(out)[0]["description"] == read, out[:400]
    for block in ("|", ">-"):
        try:
            h.render_agent(DEFINITION.format(tools="Read").replace(line, f"description: {block}"), "toy.md")
        except h.HarnessError as exc:
            assert "block value" in str(exc)
        else:
            raise AssertionError("a block value was rendered as text")


# --------------------------------------------------------------------------- the ceiling

def test_verifier_has_no_edit_and_research_edits_only_its_work_files():
    v, r = stack("cti-verification"), stack("cti-research")
    for path in ("entries/2026-12-31/x.md", "work/run/findings.S1.yaml", "state/cves_seen.json", "tools/x.py", "CLAUDE.md"):
        assert h.effect(v, "edit", path) == "deny", path
    for path in ("work/run/findings.S1.yaml", "work/run/url-liveness.tsv", "work/run/deep/x.md"):
        assert h.effect(r, "edit", path) == "allow", path
    for path in ("entries/2026-12-31/x.md", "runs/2026-12-31/r.md", "state/cves_seen.json", "tools/x.py", "CLAUDE.md",
                 ".claude/agents/cti-research.md", ".opencode/agents/cti-research.md", "opencode.jsonc", "workx/a.md"):
        assert h.effect(r, "edit", path) == "deny", path
    for rules in (v, r):
        for action, res in (("read", "entries/x.md"), ("read", ".env"), ("grep", "CVE-"), ("glob", "entries/*.md"),
                            ("webfetch", "https://example.org/a"), ("shell", "python3 tools/fetch_source.py extract 'https://a'"),
                            ("external_directory", "/tmp/x/*")):
            assert h.effect(rules, action, res) == "allow", (action, res)
        # Denied for every resource, so OpenCode takes the tool out of the list.
        for action in ("subagent", "question", "skill", "websearch", "execute", "generate_image", "todowrite", "some_mcp_tool"):
            assert h.effect(rules, action, "*") == "deny" and h.effect(rules, action, "cti-research") == "deny", action


def test_the_ceiling_follows_the_tools_line():
    assert h.subagent_rules(["Read"])[:2] == [("*", "*", "deny"), ("read", "*", "allow")]
    assert ("edit", "work/*", "allow") not in h.subagent_rules(["Read", "Bash", "Grep", "Glob", "WebFetch", "WebSearch"])
    for tools in (["Read", "Write"], ["Read", "Edit"], ["Edit", "Write", "Read"]):
        rules = h.subagent_rules(tools)
        assert [r for r in rules if r[0] == "edit"] == [("edit", "work/*", "allow")], rules
    without, with_shell = h.subagent_rules(["Read"]), h.subagent_rules(["Read", "Bash"])
    assert not [r for r in without if r[0] == "shell"] and ("shell", "*", "allow") in with_shell
    # the generated files say what the definitions' own lines give
    for src in h.sources():
        claude, _ = h.split_definition(src.read_text(encoding="utf-8"), src.name)
        front, _ = front_and_body((ROOT / h.AGENT_DIR / src.name).read_text(encoding="utf-8"))
        want = h.subagent_rules(h.role_tools(claude, src.name), src.name)
        assert [(r["action"], r["resource"], r["effect"]) for r in front["permissions"]] == want, src.name
    # and a changed line changes the file
    more = front_and_body(h.render_agent(DEFINITION.format(tools="Read, Edit"), "toy.md"))[0]["permissions"]
    less = front_and_body(h.render_agent(DEFINITION.format(tools="Read"), "toy.md"))[0]["permissions"]
    assert {"action": "edit", "resource": "work/*", "effect": "allow"} in more
    assert not [r for r in less if r["action"] == "edit"]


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


def test_an_unknown_tool_stops_the_generation():
    for tools, word in (("Read, Frobnicate", "Frobnicate"), ("Read, NotebookEdit", "NotebookEdit"), ("Read, Agent", "never spawns")):
        try:
            h.render_agent(DEFINITION.format(tools=tools), "toy.md")
        except h.HarnessError as exc:
            assert word in str(exc) and "toy.md" in str(exc), exc
        else:
            raise AssertionError(f"`tools: {tools}` was rendered")
    for broken, word in ((DEFINITION.replace("tools: {tools}\n", ""), "no `tools:`"),
                         (DEFINITION.format(tools="Read").replace("description: Toy", "descr: Toy"), "no `description:`"),
                         ("# no frontmatter\n", "no frontmatter"), ("---\ntools: Read\n", "never closes")):
        try:
            h.render_agent(broken, "toy.md")
        except h.HarnessError as exc:
            assert word in str(exc), exc
        else:
            raise AssertionError(f"rendered: {broken[:40]!r}")
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        (root / h.SOURCE_DIR / "cti-research.md").write_text(DEFINITION.format(tools="Read, Frobnicate"), encoding="utf-8")
        before = (root / h.AGENT_DIR / "cti-research.md").read_bytes()
        for mode in ("--check", "--write"):
            p = run_tool(root, mode)
            assert p.returncode == 2 and "Frobnicate" in p.stderr, (mode, p.returncode, p.stderr)
        assert (root / h.AGENT_DIR / "cti-research.md").read_bytes() == before, "a failed generation wrote a file"


def test_a_providers_grant_gives_no_rule_and_stops_nothing():
    """An intel provider of the profile puts `mcp__<server>__*` on a `tools:` line. OpenCode has no such server."""
    plain = h.render_agent(DEFINITION.format(tools="Read, Bash"), "toy.md")
    granted = h.render_agent(DEFINITION.format(tools="Read, Bash, mcp__example-intel__*, mcp__second_intel__*"), "toy.md")
    assert granted == plain and "intel" not in granted, "a grant changed what the role gets under OpenCode"
    front, _ = h.split_definition(DEFINITION.format(tools="Read, Bash, mcp__example-intel__*"), "toy.md")
    assert h.role_tools(front, "toy.md") == ["Read", "Bash"]
    # one named tool of a server, or a name that is no grant, is nothing the composer writes: it still stops
    for tools in ("Read, mcp__example-intel__search", "Read, mcp__*", "Read, mcp____*"):
        try:
            h.render_agent(DEFINITION.format(tools=tools), "toy.md")
        except h.HarnessError as exc:
            assert "mcp__" in str(exc), exc
        else:
            raise AssertionError(f"`tools: {tools}` was rendered")
    # and the instruction file needs no line for it: a grant names a server of one organization
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        src = root / h.SOURCE_DIR / "cti-research.md"
        text = src.read_text(encoding="utf-8")
        line = next(ln for ln in text.splitlines() if ln.startswith("tools:"))
        src.write_text(text.replace(line, line + ", mcp__example-intel__*", 1), encoding="utf-8")
        assert "mcp__example-intel__*" not in h.used_tools(root) and h.problems(root) == [], h.problems(root)
        assert run_tool(root, "--check").returncode == 0, "the grant alone is no drift of the OpenCode copy"
    only = DEFINITION.format(tools="mcp__example-intel__*")
    try:
        h.render_agent(only, "toy.md")
    except h.HarnessError as exc:
        assert "no `tools:`" in str(exc), exc
    else:
        raise AssertionError("a line of grants alone was rendered")


# --------------------------------------------------------------------------- drift

def test_drift_is_found_named_and_repaired():
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        assert run_tool(root, "--check").returncode == 0
        agent, source = root / h.AGENT_DIR / "cti-verification.md", root / h.SOURCE_DIR / "cti-verification.md"
        cases = {
            "a generated body edited by hand": (agent, lambda t: t.replace("# CTI Verification Sub-Agent", "# CTI Verification Sub-Agent!")),
            "a permission added by hand": (agent, lambda t: t.replace("permissions:\n", 'permissions:\n  - action: "edit"\n    resource: "*"\n    effect: allow\n', 1)),
            "a definition changed and not regenerated": (source, lambda t: t + "\nOne more rule.\n"),
            "a tool added to the definition": (source, lambda t: t.replace("tools: Read,", "tools: Edit, Read,", 1)),
            "the configuration edited by hand": (root / h.CONFIG, lambda t: t.replace('"25%"', '"5%"')),
            "the plugin's agent list edited by hand": (root / h.PLUGIN, lambda t: t.replace('"cti-research", ', "")),
        }
        for label, (path, change) in cases.items():
            saved = path.read_text(encoding="utf-8")
            assert change(saved) != saved, f"{label}: the test's change does nothing"
            path.write_text(change(saved), encoding="utf-8")
            p = run_tool(root, "--check")
            rel = (h.AGENT_DIR + "/cti-verification.md") if path in (agent, source) else path.relative_to(root).as_posix()
            assert p.returncode == 1, f"{label}: exit {p.returncode}\n{p.stdout}{p.stderr}"
            assert f"drift: {rel}" in p.stdout and h.WRITE_CMD in p.stdout + p.stderr, f"{label}:\n{p.stdout}{p.stderr}"
            path.write_text(saved, encoding="utf-8")
        # --write repairs: a changed definition, a deleted file, a stale file of a definition that is gone
        source.write_text(source.read_text(encoding="utf-8").replace("tools: Read,", "tools: Edit, Read,", 1) + "\nOne more rule.\n",
                          encoding="utf-8")
        (root / h.CONFIG).unlink()
        shutil.copy2(agent, root / h.AGENT_DIR / "gone.md")
        (root / h.AGENT_DIR / "mine.md").write_text("---\ndescription: by hand\n---\nx\n", encoding="utf-8")
        assert run_tool(root, "--check").returncode == 1
        p = run_tool(root, "--write")
        assert "generated: opencode.jsonc" in p.stdout and "removed: .opencode/agents/gone.md" in p.stdout, p.stdout
        assert p.returncode == 1 and "mine.md has no definition" in p.stdout, "a file nobody generated is reported, never deleted"
        (root / h.AGENT_DIR / "mine.md").unlink()
        assert run_tool(root, "--check").returncode == 0
        text = agent.read_text(encoding="utf-8")
        assert text.endswith("\nOne more rule.\n") and 'resource: "work/*"' in text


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
        assert seen == [("compose", False), ("sync", False)], "the layer is checked after the blocks are composed"
        assert run("--check", (False, ["drift: .opencode/agents/cti-research.md"])) == 3, "a drift of the layer is a drift"
        del seen[:]
        assert run("--write", (True, ["generated: x"])) == 0 and seen == [("compose", True), ("sync", True)]
        out = run("--write", h.HarnessError("toy.md: `tools:` names Frobnicate"))
        assert str(out).startswith("exit 2") and "Frobnicate" in str(out), out
        out = run("--write", (False, ["broken: AGENTS.md: must not exist at the root"]))
        assert str(out).startswith("exit 2") and "AGENTS.md" in str(out), out
    finally:
        cp.compose, cp.load_warnings, h.sync, sys.argv = saved


# --------------------------------------------------------------------------- the tool-name map

def test_every_tool_the_prompts_name_has_a_line_in_the_map():
    used = h.used_tools()
    assert {"Bash", "Read", "WebFetch"} <= set(used), f"the search found too little: {sorted(used)}"
    have = h.mapped_tools((ROOT / h.INSTRUCTIONS).read_text(encoding="utf-8"))
    missing = {n: files for n, files in used.items() if n not in have}
    assert not missing, f"{h.INSTRUCTIONS} has no line for {missing}"
    assert not [p for p in h.problems() if "no line for" in p]
    # every Claude Code tool a definition may hold has a line too, used today or not
    assert set(h.TOOL_MAP) <= have, sorted(set(h.TOOL_MAP) - have)


def test_the_search_for_tool_names_finds_each_form():
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        (root / "prompts" / "extra.md").write_text(
            "Wait with the `Monitor` tool. Continue it (SendMessage to its id). Never `Skill(x)`.\n"
            "Call `FooBar` tool once. PowerShell and `CLEAN` and `Unswept` are no tools. A Read of a file is prose.\n",
            encoding="utf-8")
        (root / h.SOURCE_DIR / "cti-research.md").write_text(DEFINITION.format(tools="Read, NotebookEdit"), encoding="utf-8")
        used = h.used_tools(root)
        assert {"Monitor", "SendMessage", "Skill", "FooBar", "NotebookEdit"} <= set(used), sorted(used)
        assert not {"PowerShell", "CLEAN", "Unswept"} & set(used), sorted(used)
        assert used["Monitor"] == ["prompts/extra.md"] and ".claude/agents/cti-research.md" in used["NotebookEdit"]
        gaps = [p for p in h.problems(root) if "no line for" in p]
        assert len(gaps) == 4 and all(n in " ".join(gaps) for n in ("Monitor", "Skill", "FooBar", "NotebookEdit")), gaps
        inst = root / h.INSTRUCTIONS
        inst.write_text(inst.read_text(encoding="utf-8") + "- `Monitor`, `Skill` and `FooBar` → no such tool.\n- `NotebookEdit` -> none.\n",
                        encoding="utf-8")
        assert not [p for p in h.problems(root) if "no line for" in p]
    assert h.mapped_tools("- `Write`, `Edit` → `write`\n- `Bash` -> `shell`\nprose `Agent` → x\n- text `Glob` → y\n") == {"Write", "Edit", "Bash"}


def test_the_instruction_file_is_short_and_states_the_harness_facts():
    text = (ROOT / h.INSTRUCTIONS).read_text(encoding="utf-8")
    assert len(text.splitlines()) <= 60 and len(text) <= 6000, "it is read again on every call of every agent"
    assert "\u2014" not in text, "no em dash (.claude/memory/ui-writing-style.md)"
    for fact in ("`subagent`", "`shell`", "timeout: 600000", "python3 tools/wait_agents.py", "<background-result>",
                 "tools/fetch_source.py --run <run-id> search", "work/<run-id>/todo.md", "sessionID", "no PushNotification tool",
                 ".claude/memory/", "# Your Model", "CTIPILOT_MODEL_NAME", "CTIPILOT_SUBAGENT_MODEL_NAME"):
        assert fact in text, f"{h.INSTRUCTIONS} does not say: {fact}"
    for cmd in re.findall(r"python3 (tools/[a-z_]+\.py)", text):
        assert (ROOT / cmd).is_file(), f"{h.INSTRUCTIONS} names {cmd}, which does not exist"


# --------------------------------------------------------------------------- the configuration and the plugin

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


def test_web_search_is_off_until_a_launcher_adds_its_rules():
    frag = h.websearch_config()
    with_search = [n for n in ("cti-research", "cti-verification")
                   if "WebSearch" in h.role_tools(h.split_definition((ROOT / h.SOURCE_DIR / f"{n}.md").read_text(encoding="utf-8"), n)[0], n)]
    assert sorted(frag["agents"]) == sorted(with_search) and frag["permissions"]
    for name in with_search:
        assert h.effect(stack(name), "websearch", "CVE-2026-1 exploited") == "deny"
        # a launcher's document is read after the project's, so its rules stand last (OpenCode 2.6.7, run by hand)
        assert h.effect(stack(name, frag["agents"][name]["permissions"]), "websearch", "CVE-2026-1 exploited") == "allow"
        assert h.effect(stack(name, frag["agents"][name]["permissions"]), "edit", "entries/x.md") == "deny"
    assert set(frag) <= {"agents", "permissions"}, "no provider and no key: those are the launcher's"
    p = run_tool(ROOT, "--websearch-config")
    assert p.returncode == 0 and json.loads(p.stdout) == frag


def test_the_plugin_names_the_agents_of_the_definitions():
    text = (ROOT / h.PLUGIN).read_text(encoding="utf-8")
    assert h.PLUGIN_LINE.findall(text) == [h.plugin_line(h.omit_ids())], "run `python3 tools/harness_files.py --write`"
    assert {"cti-research", "cti-verification"} <= set(h.omit_ids()), "both definitions say omitClaudeMd: true"
    assert "experimental" in text.lower() and h.OPENCODE_VERSION in text, "the hook rests on a field upstream calls experimental"
    script = re.search(r'const PRECOMPACT = "([^"]+)"', text)
    assert script and (ROOT / script[1]).is_file(), "the compaction hook runs the PreCompact script, so its text exists once"
    settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
    assert script[1] in json.dumps(settings["hooks"]["PreCompact"]), "the same script Claude Code runs"
    imports = re.findall(r'^import .* from "([^"]+)"$', text, re.M)
    assert imports and all(i == "@opencode/plugin" or i.startswith("node:") for i in imports), f"no npm dependency: {imports}"
    assert "catch" in text and "Instructions from: " in text


def test_no_agents_md_and_no_file_the_plugin_would_split_wrong():
    assert not (ROOT / "AGENTS.md").exists(), "OpenCode would read AGENTS.md in place of CLAUDE.md"
    assert h.problems() == [], h.problems()
    with tempfile.TemporaryDirectory(prefix="harness-") as td:
        root = copy_layer(Path(td))
        (root / "AGENTS.md").write_text("# rules\n", encoding="utf-8")
        with (root / "CLAUDE.md").open("a", encoding="utf-8") as f:
            f.write("\nInstructions from: somewhere\n")
        (root / h.PLUGIN).unlink()
        found = " | ".join(h.problems(root))
        assert "AGENTS.md: must not exist" in found and "CLAUDE.md: a line starts with" in found and "ctipilot.ts: missing" in found, found
        p = run_tool(root, "--check")
        assert p.returncode == 1 and "broken: AGENTS.md" in p.stdout, p.stdout


def test_claude_code_reads_none_of_it():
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
