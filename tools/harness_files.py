#!/usr/bin/env python3
"""The OpenCode layer, generated from the single sources and checked for drift.

    python3 tools/harness_files.py --check            exit 0 in sync, 1 on drift or a broken rule, 2 on a source it cannot read
    python3 tools/harness_files.py --write            regenerate
    python3 tools/harness_files.py --websearch-config the JSON a launcher adds to switch web search on

The prompts and the agent bodies exist once, in prompts/ and .claude/agents/.
A local run under OpenCode (pinned: 2.6.7, npm `@opencode/cli`) needs the same
text in another shape, so this tool writes it and the gate fails when a copy
has moved away from its source:

    .opencode/agents/<name>.md       generated. The body of .claude/agents/<name>.md byte for byte (the
                                     composed ORG-PROFILE blocks included, so `compose_prompts.py --write`
                                     runs this after it composed), under OpenCode frontmatter. The
                                     permissions come from the definition's `tools:` line through TOOL_MAP.
    opencode.jsonc                   generated. The platform part only: the instruction file, what the
                                     main agent may use, compaction, and the rule that only the provider
                                     named `local` may be used. No provider, no model, no address and no
                                     key: a launcher passes those at start (OPENCODE_CONFIG_CONTENT), and
                                     without them a run stops instead of reaching a hosted model.
    .opencode/plugins/ctipilot.ts    written by hand, one generated line: the agents that start without
                                     CLAUDE.md (`omitClaudeMd: true` in the definition).
    .opencode/instructions/harness.md  written by hand: the tool-name map and the harness facts. Checked:
                                     every Claude Code tool the prompts and definitions name has a line.

Claude Code reads none of these files. No AGENTS.md may exist at the root: under
OpenCode it would replace CLAUDE.md.

`compose_prompts.py --check` and `--write` call `sync()`, so one command keeps
both layers. Stdlib only, as compose_prompts.py is.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OPENCODE_VERSION = "2.6.7"  # what the frontmatter, the rules and the plugin were tested with

SOURCE_DIR = ".claude/agents"
AGENT_DIR = ".opencode/agents"
CONFIG = "opencode.jsonc"
INSTRUCTIONS = ".opencode/instructions/harness.md"
PLUGIN = ".opencode/plugins/ctipilot.ts"
WRITE_CMD = "python3 tools/harness_files.py --write"

# --------------------------------------------------------------------------- the one mapping table
#
# Claude Code tool name -> OpenCode permission action. The generated rules of
# both sub-agents, the main agent's rules in opencode.jsonc, the launcher's web
# search rules and the tests all read this table. A name it does not hold stops
# the generation.
TOOL_MAP = {
    "Read": "read",
    "Grep": "grep",
    "Glob": "glob",
    "Bash": "shell",
    "WebFetch": "webfetch",
    "WebSearch": "websearch",
    "Write": "edit",      # OpenCode's `edit` action covers its edit, write and patch tools
    "Edit": "edit",
    "Agent": "subagent",
}
# What the composer writes into a `tools:` line while the profile names an intel provider (`intel_providers`,
# tools/compose_prompts.py): every tool of one MCP server. Under OpenCode no MCP server is configured and the
# generated configuration refuses one, so such a name gives no rule and the tool stays denied with everything else.
PROVIDER_GRANT_RE = re.compile(r"^mcp__[A-Za-z0-9]+(?:[_-][A-Za-z0-9]+)*__\*$")
# Named by the role, not offered: a local run has no search provider, and a call without one ends the run with
# exit 1 (probe 7). `python3 tools/fetch_source.py search` is the search path. A launcher that configured a
# provider adds the rules of `websearch_config()`.
OFF_BY_DEFAULT = {"websearch"}
# What a sub-agent may reach of an action it has (docs/operating.md § Sub-agent capability ceiling).
# No entry means every resource. `*` also matches `/`, so `work/*` covers every depth.
SUBAGENT_SCOPE = {"edit": "work/*"}
SUBAGENT_NEVER = {"subagent"}  # a sub-agent never spawns
# The main agent composes, commits and publishes: the full set, as under Claude Code.
MAIN_TOOLS = ("Read", "Grep", "Glob", "Bash", "Write", "Edit", "WebFetch", "WebSearch", "Agent")
# Needed beside the tools: without it the first rule (deny everything) also refuses the temp directory and
# every other path outside the checkout that a tool or a shell command touches (probe 6).
ALWAYS = ("external_directory",)

# Git commands that change the repository, the index, the worktree or a remote. A sub-agent's shell refuses
# them. They stand after `shell * allow`, because the last matching rule wins. A pattern is matched against
# each command the scanner finds in a compound command, and ` *` at its end also matches the bare command.
GIT_WRITE = ("add", "am", "apply", "branch -D", "branch -d", "branch -M", "branch -m", "branch --delete",
             "branch --move", "checkout", "cherry-pick", "clean", "commit", "config", "merge", "mv", "pull",
             "push", "rebase", "remote", "reset", "restore", "revert", "rm", "stash", "switch", "tag",
             "update-ref", "worktree")
# `git -C <dir> push`, `git -c k=v commit`, `git --no-pager push`: the same verbs behind a global option.
GIT_OPTION_FORM = "git -* {verb} *"
# The pipeline's own tools that push or merge. Only the main agent and the launcher run them.
PUSH_TOOLS = ("python3 tools/publish_run.py *", "python3 tools/ci.py *")

# The tools of Claude Code 2.1.358 (https://code.claude.com/docs/en/tools-reference, read 2026-12-31), and
# three older names. `used_tools` looks for these names in the prompts and definitions. Left out: PowerShell,
# which in this repository's texts is the Windows shell an attacker uses, never a tool of the agent.
CLAUDE_CODE_TOOLS = frozenset("""
Agent Artifact AskUserQuestion Bash CodeHost CronCreate CronDelete CronList Edit EndConversation EnterPlanMode
EnterWorktree ExitPlanMode ExitWorktree Glob Grep ListAgents ListConnectors ListMcpResourcesTool ListPlugins
ListSkills LSP McpEvents Monitor NotebookEdit PushNotification Read ReadMcpResourceTool
ReadNotifications RemoteTrigger REPL ReportFindings ScheduleWakeup SearchMcpRegistry SearchPlugins SearchSkills
SendFeedback SendMessage SendUserFile ShareOnboardingGuide Skill SubagentHandback SuggestConnectors
SuggestPluginInstall SuggestSkills Task TaskCreate TaskGet TaskList TaskOutput TaskStop TaskUpdate TodoWrite
ToolSearch WaitForMcpServers WebFetch WebSearch Workflow Write MultiEdit BashOutput KillShell
""".split())
# Where a tool name counts. prompts/CHANGELOG.md is history: it names tools no agent is told to use.
TOOL_NAME_SOURCES = ("prompts/*.md", f"{SOURCE_DIR}/*.md")
TOOL_NAME_SKIP = {"prompts/CHANGELOG.md"}

# The provider id a launcher gives its inference server. Every other provider is refused by policy, so a bare
# `opencode run` in this repository finds no model and ends with exit 1. Without the policy OpenCode 2.6.7 falls
# back to a hosted model and would send the fire's prompt there (follow-up probe F). `policies` with
# `provider.use` is the current key (https://opencode.ai/docs/policies/); `enabled_providers` is deprecated.
LOCAL_PROVIDER = "local"
POLICIES = [{"action": "provider.use", "resource": "*", "effect": "deny"},
            {"action": "provider.use", "resource": LOCAL_PROVIDER, "effect": "allow"}]
# What opencode.jsonc may hold, and what it never holds.
CONFIG_KEYS = {"$schema", "instructions", "permissions", "policies", "compaction"}
DEPLOYMENT_KEY = re.compile(r"provider|model|base_?url|api_?key|token|secret|password|header|websearch|mcp|server", re.I)
# One request of the main agent re-reads every tool description, so the summary comes early enough to leave
# room for a full turn (Claude Code here: a 400 K window, compaction near 300 K). `background` writes summaries
# ahead of time with requests of their own: off, because a local server often has one slot.
COMPACTION = {"auto": True, "background": False, "buffer": "25%"}

PLUGIN_LINE = re.compile(r"^const OMIT_CLAUDE_MD = new Set<string>\(\[[^\]\n]*\]\)$", re.M)


class HarnessError(Exception):
    """A source this tool cannot turn into the OpenCode layer."""


# --------------------------------------------------------------------------- reading a definition

def split_definition(text: str, source: str) -> tuple[dict[str, str], str]:
    """(frontmatter as written, one value per key) and the body, byte for byte."""
    if not text.startswith("---\n"):
        raise HarnessError(f"{source}: no frontmatter (the file must start with `---`)")
    end = text.find("\n---\n", 3)
    if end < 0:
        raise HarnessError(f"{source}: the frontmatter never closes")
    front: dict[str, str] = {}
    for n, line in enumerate(text[4:end].splitlines(), 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):(?: (.*))?$", line)
        if not m:
            raise HarnessError(f"{source}:{n}: frontmatter line is no `key: value` on one line: {line[:60]!r}")
        if m[1] in front:
            raise HarnessError(f"{source}:{n}: frontmatter key {m[1]!r} stands twice")
        front[m[1]] = (m[2] or "").strip()
    return front, text[end + 5:]


def _scalar(raw: str, source: str, key: str) -> str:
    """A one-line frontmatter value as text. Claude Code reads a plain value to the end of the line."""
    if raw[:1] in ("|", ">"):
        raise HarnessError(f"{source}: `{key}` is a block value. Write it on one line")
    if len(raw) >= 2 and raw[0] == raw[-1] == '"':
        try:
            return json.loads(raw)
        except ValueError as exc:
            raise HarnessError(f"{source}: `{key}` is quoted and not readable: {exc}") from None
    if len(raw) >= 2 and raw[0] == raw[-1] == "'":
        return raw[1:-1].replace("''", "'")
    return raw


def role_tools(front: dict[str, str], source: str) -> list[str]:
    """The names of the `tools:` line, each one known to TOOL_MAP. A provider's grant (`mcp__<server>__*`) is
    read and left out: it names no tool that exists under OpenCode."""
    raw = _scalar(front.get("tools", ""), source, "tools")
    names = [t.strip() for t in raw.split(",") if t.strip() and not PROVIDER_GRANT_RE.match(t.strip())]
    if not names:
        raise HarnessError(f"{source}: no `tools:` line. A definition without one gets every tool under Claude "
                           "Code, and this tool derives no ceiling from that")
    unknown = [t for t in names if t not in TOOL_MAP]
    if unknown:
        raise HarnessError(f"{source}: `tools:` names {', '.join(unknown)}, which TOOL_MAP in tools/harness_files.py "
                           "does not know. Say there what the role gets under OpenCode")
    return names


def sources(root: Path = ROOT) -> list[Path]:
    return sorted((root / SOURCE_DIR).glob("*.md"))


# --------------------------------------------------------------------------- rules

Rule = tuple[str, str, str]  # action, resource, effect


def subagent_rules(tools: list[str], source: str = "") -> list[Rule]:
    """The allow-list of one role. Everything is denied first, so `subagent`, `question`, `skill` and Code Mode
    are not offered at all, and a tool whose action stays denied leaves the tool list."""
    rules: list[Rule] = [("*", "*", "deny")]
    seen: set[str] = set()
    for tool in tools:
        action = TOOL_MAP[tool]
        if action in SUBAGENT_NEVER:
            raise HarnessError(f"{source}: `tools:` names {tool}. A sub-agent never spawns "
                               "(docs/operating.md § Sub-agent capability ceiling)")
        if action in seen or action in OFF_BY_DEFAULT:
            continue
        seen.add(action)
        rules.append((action, SUBAGENT_SCOPE.get(action, "*"), "allow"))
    rules += [(a, "*", "allow") for a in ALWAYS]
    if "shell" in seen:
        rules += shell_denies()
    return rules


def shell_denies() -> list[Rule]:
    out = [("shell", f"git {verb} *", "deny") for verb in GIT_WRITE]
    out += [("shell", GIT_OPTION_FORM.format(verb=verb), "deny") for verb in GIT_WRITE]
    return out + [("shell", cmd, "deny") for cmd in PUSH_TOOLS]


def main_rules(agent_ids: list[str]) -> list[Rule]:
    """The global rules. They stand before every agent's own, so a sub-agent's list starts from its own deny."""
    rules: list[Rule] = [("*", "*", "deny")]
    seen: set[str] = set()
    for tool in MAIN_TOOLS:
        action = TOOL_MAP[tool]
        if action in seen or action in OFF_BY_DEFAULT:
            continue
        seen.add(action)
        if action == "subagent":  # only the two named sub-agents, never `general` or `explore`
            rules += [(action, a, "allow") for a in agent_ids]
        else:
            rules.append((action, "*", "allow"))
    return rules + [(a, "*", "allow") for a in ALWAYS]


def _glob(pattern: str) -> re.Pattern[str]:
    return re.compile("".join(".*" if c == "*" else "." if c == "?" else re.escape(c) for c in pattern), re.S)


def matches(pattern: str, value: str) -> bool:
    """OpenCode's whole-value wildcard: `*` is any run of characters, `/` too, `?` is one. A pattern that ends
    in ` *` also matches the value without arguments (https://opencode.ai/docs/permissions/ § Matching)."""
    if _glob(pattern).fullmatch(value):
        return True
    return pattern.endswith(" *") and bool(_glob(pattern[:-2]).fullmatch(value))


def effect(rules: list[Rule], action: str, resource: str) -> str:
    """What the last matching rule says. `ask` when none matches, as OpenCode does."""
    out = "ask"
    for act, res, eff in rules:
        if matches(act, action) and matches(res, resource):
            out = eff
    return out


def websearch_config(root: Path = ROOT) -> dict:
    """What a launcher merges into OPENCODE_CONFIG_CONTENT, beside its `websearch` provider, to offer the
    `websearch` tool: to the main agent, and to each sub-agent whose definition names WebSearch. Rules of
    that document stand after the generated ones (tested with 2.6.7), so they win."""
    allow = [{"action": "websearch", "resource": "*", "effect": "allow"}]
    agents = {}
    for src in sources(root):
        rel = f"{SOURCE_DIR}/{src.name}"
        front, _ = split_definition(src.read_bytes().decode("utf-8"), rel)
        if "WebSearch" in role_tools(front, rel):
            agents[src.stem] = {"permissions": allow}
    out: dict = {"agents": agents}
    if "WebSearch" in MAIN_TOOLS:
        out["permissions"] = allow
    return out


# --------------------------------------------------------------------------- rendering

def _yaml(value: str) -> str:
    """A YAML double-quoted scalar: JSON's escapes are a subset of YAML's."""
    return json.dumps(value, ensure_ascii=False)


def render_agent(text: str, source: str) -> str:
    front, body = split_definition(text, source)
    tools = role_tools(front, source)
    desc = _scalar(front.get("description", ""), source, "description")
    if not desc:
        raise HarnessError(f"{source}: no `description:`. OpenCode shows it to the agent that chooses a sub-agent")
    off = [t for t in tools if TOOL_MAP[t] in OFF_BY_DEFAULT]
    lines = ["---",
             f"# GENERATED by tools/harness_files.py from {source}. Do not edit.",
             "# Body: that file's body, byte for byte. Permissions: its `tools:` line",
             f"# ({', '.join(tools)}) through TOOL_MAP of the tool. To change either, edit the",
             f"# source and run: {WRITE_CMD}",
             f"description: {_yaml(desc)}",
             "mode: subagent",
             "permissions:"]
    rules = subagent_rules(tools, source)
    first_deny = next((n for n, rule in enumerate(rules) if n and rule[2] == "deny"), None)
    for n, (action, resource, eff) in enumerate(rules):
        if n == 1:
            lines.append("  # What the role may use. The last matching rule wins, so everything else stays denied.")
            if off:
                lines.append(f"  # {', '.join(off)}: off. A launcher with a search provider adds the rule "
                             "(harness_files.py --websearch-config).")
        if n == first_deny:
            lines.append("  # No git command that writes, and no publishing tool. After `shell * allow`, so these win.")
        lines += [f"  - action: {_yaml(action)}", f"    resource: {_yaml(resource)}", f"    effect: {eff}"]
    return "\n".join(lines) + "\n---\n" + body


def config_doc(agent_ids: list[str]) -> dict:
    return {"$schema": "https://opencode.ai/config.json",
            "instructions": [INSTRUCTIONS],
            "permissions": [{"action": a, "resource": r, "effect": e} for a, r, e in main_rules(agent_ids)],
            "policies": [dict(p) for p in POLICIES],
            "compaction": dict(COMPACTION)}


def render_config(agent_ids: list[str]) -> str:
    head = [f"// GENERATED by tools/harness_files.py. Do not edit: {WRITE_CMD}",
            f"// The platform part of the OpenCode configuration (tested with OpenCode {OPENCODE_VERSION}). Claude Code never reads it.",
            "// `instructions`: the tool-name map and the harness facts, for the main agent and the sub-agents.",
            "// `permissions`: what the main agent may use. The sub-agents' own lists are in .opencode/agents/.",
            f"// `policies`: only the provider `{LOCAL_PROVIDER}` may be used, and this file defines none. So a run without a",
            "// launcher's configuration finds no model and stops. It never falls back to a hosted one.",
            "// Provider, model, context limits, timeouts and web search are values of one deployment. A launcher",
            "// passes them at start in OPENCODE_CONFIG_CONTENT, which is read after this file. Never write them here."]
    return "\n".join(head) + "\n" + json.dumps(config_doc(agent_ids), indent=2) + "\n"


def load_jsonc(text: str) -> dict:
    """JSON with whole-line `//` comments, which is all this tool writes."""
    return json.loads("\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith("//")))


def config_problems(doc: object) -> list[str]:
    """Why a document is no platform configuration: a key outside the five, a deployment value anywhere, or
    a provider policy that lets a hosted model in."""
    if not isinstance(doc, dict):
        return [f"{CONFIG}: not an object"]
    out = [f"{CONFIG}: key {k!r} is no platform key ({', '.join(sorted(CONFIG_KEYS))})" for k in doc if k not in CONFIG_KEYS]

    def walk(node: object, path: str) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                if DEPLOYMENT_KEY.search(str(k)):
                    out.append(f"{CONFIG}: {path}{k} is a value of one deployment. The launcher passes it at start")
                walk(v, f"{path}{k}.")
        elif isinstance(node, list):
            for v in node:
                walk(v, path)
        elif isinstance(node, str) and re.search(r"https?://(?!opencode\.ai/config\.json$)|\{env:|\{file:", node):
            out.append(f"{CONFIG}: {path[:-1]} holds an address or a reference to the environment: {node[:40]!r}")
    walk({k: v for k, v in doc.items() if k not in ("permissions", "policies")}, "")
    if doc.get("policies") != POLICIES:
        out.append(f"{CONFIG}: `policies` must refuse every provider but `{LOCAL_PROVIDER}`, or a run without a launcher's "
                   "configuration reaches a hosted model")
    return out


def omit_ids(root: Path = ROOT) -> list[str]:
    """The agents whose definition says `omitClaudeMd: true`."""
    out = []
    for src in sources(root):
        front, _ = split_definition(src.read_bytes().decode("utf-8"), f"{SOURCE_DIR}/{src.name}")
        if front.get("omitClaudeMd", "").lower() == "true":
            out.append(src.stem)
    return out


def plugin_line(ids: list[str]) -> str:
    return "const OMIT_CLAUDE_MD = new Set<string>([" + ", ".join(json.dumps(i) for i in ids) + "])"


# --------------------------------------------------------------------------- the tool-name map

def used_tools(root: Path = ROOT) -> dict[str, list[str]]:
    """Claude Code tool name -> the files that name it, over the prompts and the agent definitions.
    A name counts in backticks (`Read`, `Bash(`), on a `tools:` line, or as a bare word when it has a
    capital inside (SendMessage). A backticked CamelCase word before "tool" or "call" counts too, whatever
    it is, so a tool this file's list does not know is still found."""
    found: dict[str, set[str]] = {}
    for pattern in TOOL_NAME_SOURCES:
        for f in sorted(root.glob(pattern)):
            rel = f.relative_to(root).as_posix()
            if rel in TOOL_NAME_SKIP:
                continue
            text = f.read_text(encoding="utf-8")
            names = set(re.findall(r"`([A-Za-z][A-Za-z_]+)(?:\(|`)", text)) & CLAUDE_CODE_TOOLS
            names |= {n for n in re.findall(r"\b[A-Z][a-z]+[A-Z][A-Za-z]+\b", text) if n in CLAUDE_CODE_TOOLS}
            names |= set(re.findall(r"`([A-Z][a-z]+(?:[A-Z][a-z]+)*)` (?:tool|call)s?\b", text))
            if text.startswith("---\n"):
                try:
                    front = split_definition(text, rel)[0]
                    names |= {t.strip() for t in _scalar(front.get("tools", ""), rel, "tools").split(",")
                              if t.strip() and not PROVIDER_GRANT_RE.match(t.strip())}  # a grant names a server, no tool
                except HarnessError:
                    pass  # `expected` reports a definition it cannot read
            for n in names:
                found.setdefault(n, set()).add(rel)
    return {n: sorted(v) for n, v in sorted(found.items())}


def mapped_tools(text: str) -> set[str]:
    """The Claude Code names the instruction file gives a line: the backticked names before the arrow of a
    list line, as in "- `Write`, `Edit` → `write`, `edit`"."""
    out: set[str] = set()
    for line in text.splitlines():
        m = re.match(r"^- ((?:`[A-Za-z_]+`(?:, | and )?)+) (?:→|->)", line)
        if m:
            out |= set(re.findall(r"`([A-Za-z_]+)`", m[1]))
    return out


# --------------------------------------------------------------------------- check and write

def expected(root: Path = ROOT) -> dict[str, str]:
    """Every generated file, whole: path -> content."""
    out: dict[str, str] = {}
    ids = []
    for src in sources(root):
        rel = f"{SOURCE_DIR}/{src.name}"
        out[f"{AGENT_DIR}/{src.name}"] = render_agent(src.read_bytes().decode("utf-8"), rel)
        ids.append(src.stem)
    if not ids:
        raise HarnessError(f"{SOURCE_DIR}/ holds no definition")
    out[CONFIG] = render_config(ids)
    return out


def problems(root: Path = ROOT) -> list[str]:
    """What is wrong beside drift: rules no generation can repair."""
    out: list[str] = []
    for name in ("AGENTS.md", "agents.md"):
        if (root / name).exists():
            out.append(f"{name}: must not exist at the root. OpenCode would read it in place of CLAUDE.md "
                       "(what only OpenCode needs stands in " + INSTRUCTIONS + ")")
    inst = root / INSTRUCTIONS
    if not inst.is_file():
        out.append(f"{INSTRUCTIONS}: missing. {CONFIG} names it under `instructions`")
    else:
        text = inst.read_text(encoding="utf-8")
        have = mapped_tools(text)
        for name, files in used_tools(root).items():
            if name not in have:
                out.append(f"{INSTRUCTIONS}: no line for the Claude Code tool `{name}` ({', '.join(files[:3])} "
                           f"name it). Add one: \"- `{name}` → what to use here\"")
        if re.search(r"^Instructions from: ", text, re.M):
            out.append(f"{INSTRUCTIONS}: a line starts with \"Instructions from: \", the mark the plugin splits on")
    claude = root / "CLAUDE.md"
    if claude.is_file() and re.search(r"^Instructions from: ", claude.read_text(encoding="utf-8"), re.M):
        out.append("CLAUDE.md: a line starts with \"Instructions from: \", the mark the plugin splits on")
    if not (root / PLUGIN).is_file():
        out.append(f"{PLUGIN}: missing. Without it every sub-agent reads CLAUDE.md, and a compaction loses "
                   "what .claude/hooks/precompact.sh says")
    cfg = root / CONFIG
    if cfg.is_file():
        try:
            out += config_problems(load_jsonc(cfg.read_text(encoding="utf-8")))
        except ValueError:
            pass  # reported as drift
    return out


def sync(write: bool, root: Path = ROOT) -> tuple[bool, list[str]]:
    """Check or write the layer. (in sync, one message per file). Raises HarnessError on a source it cannot use."""
    want = expected(root)
    messages: list[str] = []
    ok = True
    for rel, text in want.items():
        path = root / rel
        have = path.read_bytes().decode("utf-8", "replace") if path.is_file() else None
        if have == text:
            messages.append(f"in-sync: {rel}")
        elif write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
            messages.append(f"generated: {rel}")
        else:
            ok = False
            messages.append(f"drift: {rel} ({'missing' if have is None else 'differs from its source'}, run `{WRITE_CMD}`)")
    for stale in sorted((root / AGENT_DIR).glob("*.md")) if (root / AGENT_DIR).is_dir() else []:
        rel = f"{AGENT_DIR}/{stale.name}"
        if rel in want:
            continue
        if write and stale.read_text(encoding="utf-8", errors="replace").startswith("---\n# GENERATED by tools/harness_files.py"):
            stale.unlink()
            messages.append(f"removed: {rel} (its definition is gone)")
        else:
            ok = False
            messages.append(f"drift: {rel} has no definition under {SOURCE_DIR}/ (delete it, or write the definition)")
    plugin, line = root / PLUGIN, plugin_line(omit_ids(root))
    if plugin.is_file():
        text = plugin.read_text(encoding="utf-8")
        found = PLUGIN_LINE.findall(text)
        if found == [line]:
            messages.append(f"in-sync: {PLUGIN}")
        elif len(found) != 1:
            ok = False
            messages.append(f"drift: {PLUGIN} must hold the line `{line}` exactly once (found {len(found)})")
        elif write:
            plugin.write_text(PLUGIN_LINE.sub(lambda _m: line, text), encoding="utf-8")
            messages.append(f"generated: {PLUGIN} (the OMIT_CLAUDE_MD line)")
        else:
            ok = False
            messages.append(f"drift: {PLUGIN} (the OMIT_CLAUDE_MD line differs from `omitClaudeMd` in the definitions, "
                            f"run `{WRITE_CMD}`)")
    for p in problems(root):
        ok = False
        messages.append(f"broken: {p}")
    return ok, messages


def after_compose(write: bool, in_sync: bool, messages: list[str]) -> tuple[bool, list[str]]:
    """The call of compose_prompts.py, after it composed: the definitions' bodies are final only then.
    A source this tool cannot use ends the run with exit 2 and its reason, as an unreadable profile does."""
    try:
        ok, mine = sync(write)
    except HarnessError as exc:
        print(f"harness_files: ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2) from None
    bad = [m for m in mine if m.startswith("broken: ")]
    if write and bad:
        print("\n".join(f"harness_files: {m}" for m in bad), file=sys.stderr)
        raise SystemExit(2)
    return in_sync and ok, messages + mine


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="exit 1 when a generated file differs from its source or a rule is broken")
    mode.add_argument("--write", action="store_true", help="regenerate the files")
    mode.add_argument("--websearch-config", action="store_true",
                      help="print the JSON a launcher merges into OPENCODE_CONFIG_CONTENT to offer web search")
    p.add_argument("--quiet", action="store_true", help="print only what is wrong")
    args = p.parse_args()
    try:
        if args.websearch_config:
            print(json.dumps(websearch_config(), indent=2))
            return 0
        ok, messages = sync(write=args.write)
    except HarnessError as exc:
        print(f"harness_files: ERROR: {exc}", file=sys.stderr)
        return 2
    for msg in messages:
        if not args.quiet or msg.startswith(("drift: ", "broken: ")):
            print(msg)
    if not ok:
        print(f"harness_files: the OpenCode layer does not match its sources. Run `{WRITE_CMD}` for a drift "
              "and commit the result. A `broken` line needs the edit it names", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
