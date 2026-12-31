#!/usr/bin/env python3
"""Measure one fire's token use from its own session transcripts.

    python3 tools/session_usage.py <run-id> [--write] [--json] [--since ISO] [--session ID]

Claude Code keeps every agent's transcript in the container:
`~/.claude/projects/<cwd>/<session-id>.jsonl` for the main agent and
`<session-id>/subagents/agent-*.jsonl` (with a `.meta.json`) for each
sub-agent. Every assistant line carries its API call's `usage`, and a call
split over several lines repeats the same `usage`, so calls are counted by
`message.id`.

Per agent it reports API calls, tool calls, the share of tool-using calls
that used a single tool, cache reads, cache writes (and the share written
at the one-hour TTL), output tokens (and the thinking share of them), the
first call's context (the fixed prefix), the peak context, compactions and
an estimated cost. Every call re-reads the agent's whole context, so cache
reads drive the cost (docs/measurements/2026-12-02-context-anatomy.md).

The cost is an estimate from PRICES. The Sonnet rates are solved exactly
from the billed totals of three fires (2026-12-02 20:49Z and 23:29Z,
2026-12-03 03:56Z): a five-minute cache write 2.50, a one-hour write 4.00,
a read 0.10 and output 10 USD per million tokens. The main agent of a
routine writes at the one-hour TTL, so pricing every write at the
five-minute rate put the 03:56Z fire at 11.04 USD against 11.78 billed.
The Opus rates keep the same ratios. Uncached input is priced as a
five-minute write (a handful of tokens per call). A model PRICES does not
know is counted but left unpriced. The operator's usage report (`retro.py usage`) is
authoritative where one is attached.

A local model (tools/fire.sh, the `CTIPILOT_*` variables) has no price. Its
calls and tokens are counted as far as the server reports them, its cost is
unknown and never zero. OpenCode writes no such transcripts, so there is
nothing to measure under `CTIPILOT_HARNESS=opencode`. `CLAUDE_CONFIG_DIR` moves
the whole directory, session history included
(https://code.claude.com/docs/en/env-vars, read 2026-12-31).

Haiku has no row in PRICES on purpose. The app reports 0.4 to 1.4 M Haiku
input tokens a fire (the summaries `WebFetch` makes), but those calls are not
in the transcripts: nine runs of 2026-12-20 to 2026-12-27 recorded at most
8,040 uncached input tokens. A price would have nothing to multiply. The
estimate is therefore low by their cost, and by the main models' tokens that
the app counts beyond the measurement (probably the calls after `close`).
Together that was 2 to 5 percent on those runs.

Scope: the whole session, or only the calls from `work/<run-id>/main.started_at`
on when the session began more than an hour before that stamp (an
interactive session that also ran the fire). `--since` overrides both.

`--write` saves `work/<run-id>/usage.json`, which the retrospective's facts
block carries (`publish_run.py close` runs it). Without transcripts (the fire
ran in another container) it says so and exits 0 without writing: telemetry
never blocks a fire. `--session` picks a session id (default: the
`CLAUDE_CODE_SESSION_ID` environment variable, else the newest transcript).

Exit codes: 0 measured or nothing to measure, 2 usage error.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def projects_dir() -> Path:
    """Where Claude Code keeps the transcripts: under `CLAUDE_CONFIG_DIR` when
    that moved them, else in the home directory."""
    home = Path.home() / ".claude" / "projects"
    moved = os.environ.get("CLAUDE_CONFIG_DIR", "").strip()
    moved_to = Path(moved).expanduser() / "projects" if moved else home
    return moved_to if moved_to.is_dir() else home


PROJECTS = projects_dir()

# USD per million tokens: (uncached input, five-minute cache write, one-hour
# cache write, cache read, output). Sonnet solved from billed totals 2026-12-03.
PRICES = {"opus": (5.0, 5.0, 8.0, 0.20, 20.0), "sonnet": (2.5, 2.5, 4.0, 0.10, 10.0)}
# Characters per token of tool results, measured on the 2026-12-02 16:11Z fire
# (docs/measurements/2026-12-02-context-anatomy.md): result chars against the
# context they added. Only the ranking of the heavy additions depends on it.
CHARS_PER_TOKEN = 2.27
HEAVY_SHOWN = 5
HEAVY_STORED = 12
PRICES_NOTE = ("estimate: USD per M tokens, write 5 min / 1 h / read / out: "
               "opus 5 / 8 / 0.20 / 20, sonnet 2.50 / 4 / 0.10 / 10, solved from billed totals 2026-12-03")
NAME_RE = re.compile(r"^[A-Za-z][\w.\-#]{0,40}$")
LATE_START = timedelta(hours=1)


def _ts(value) -> datetime | None:
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def _priced_run() -> bool:
    """False on a local run whose launcher named only models that are not
    Claude: a Claude id in its transcripts is an alias of the local server,
    and a price for it would be invented."""
    ids = [os.environ.get(k, "").strip() for k in ("CTIPILOT_MODEL_ID", "CTIPILOT_SUBAGENT_MODEL_ID")]
    return not any(ids) or any("claude" in i.lower() for i in ids)


def _is_claude(model: str | None) -> bool:
    return "claude" in (model or "").lower() and _priced_run()


def family(model: str | None) -> str | None:
    # a local `qwen3-opus-distill` is no Opus
    return next((f for f in PRICES if f in model.lower()), None) if _is_claude(model) else None


def _n(value) -> int:
    """A token count, 0 for one that a server left out or wrote as words."""
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def _lines(path: Path):
    with path.open(encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            try:
                doc = json.loads(raw)
            except ValueError:
                continue
            if isinstance(doc, dict):
                yield doc


def _first_prompt(path: Path) -> str:
    for doc in _lines(path):
        if doc.get("type") != "user":
            continue
        content = (doc.get("message") or {}).get("content")
        if isinstance(content, list):
            content = " ".join(b.get("text", "") for b in content if isinstance(b, dict))
        return str(content or "").strip()
    return ""


SPAWN_BRIEF_RE = re.compile(r"spawn\.((?:verify\.iter\d+(?:\.s\d+)?)|(?:[A-Z]{1,3}\d+))\.md\b")


def agent_name(path: Path, meta: dict) -> str:
    """The pipeline's own name for a sub-agent (S1, verify.iter2, DR1), taken
    from the brief its spawn message points at (2026-12-03 named its
    verifiers by their free-text descriptions, so nothing could match a
    transcript to `verify.iter2`), else its first prompt line, else its
    description."""
    text = _first_prompt(path)
    m = SPAWN_BRIEF_RE.search(text[:2000])
    if m:
        return m.group(1)
    first = text.splitlines()[0].strip() if text else ""
    return first if NAME_RE.match(first) else str(meta.get("description") or path.stem)[:40]


def _what(block: dict) -> str:
    """A tool call in a few words: the tool and what it read or ran."""
    inp = block.get("input") or {}
    name = str(block.get("name") or "?")
    detail = (inp.get("command") or inp.get("file_path") or inp.get("pattern") or inp.get("url")
              or inp.get("description") or inp.get("prompt") or "") if isinstance(inp, dict) else ""
    detail = " ".join(str(detail).split())
    if name == "Bash" and isinstance(inp, dict) and inp.get("description"):
        detail = f"{inp['description']} ({detail[:60]})"
    return f"{name}: {detail[:110]}" if detail else name


TOOL_SCRIPT_RE = re.compile(r"python3?\s+(?:-\w+\s+)*(?:\S*/)?tools/(\w+)\.py(?:\s+(?:--?[\w-]+(?:[= ]\S+)?\s+)*([a-z][\w-]*)(?=\s|$))?")


def _klass(block: dict) -> str:
    """A tool call's class for the context mix: the tool, and for Bash the
    pipeline script and subcommand it ran (`fetch_source extract`), else its
    first word, and for Read the kind of file."""
    name = str(block.get("name") or "?")
    inp = block.get("input") if isinstance(block.get("input"), dict) else {}
    if name == "Bash":
        cmd = str(inp.get("command") or "")
        m = TOOL_SCRIPT_RE.search(cmd)
        if m:
            return f"Bash {m.group(1)}" + (f" {m.group(2)}" if m.group(2) and not m.group(2).startswith("20") else "")
        for segment in re.split(r"&&|\|\||[;|\n]", cmd):
            words = [w for w in segment.replace("(", " ").split() if "=" not in w]
            if words and words[0] not in ("cd", "export", "set"):
                return f"Bash {words[0][:20]}"
        return "Bash"
    if name == "Read":
        path = str(inp.get("file_path") or "")
        for marker in ("prompts/", "/work/", "entries/", "runs/", ".claude/", "tools/"):
            if marker in path:
                return f"Read {marker.strip('/').lstrip('.')}"
        return "Read other"
    return name


def measure(path: Path, since: datetime | None) -> dict:
    """One agent's calls from one transcript file."""
    calls: dict[str, dict] = {}
    order: list[str] = []
    compactions = 0
    boundaries: list[int] = []        # calls made before each compaction
    uses: dict[str, str] = {}          # tool_use id -> "Tool: what it read"
    kinds: dict[str, tuple] = {}       # tool_use id -> (tool name, fetch_source.py runs in it)
    results: list[list] = []  # [tool_use id, chars, calls made before it arrived, calls when it left]
    for doc in _lines(path):
        when = _ts(doc.get("timestamp"))
        if since and when and when < since:
            continue
        if doc.get("type") == "system" and doc.get("subtype") == "compact_boundary":
            compactions += 1
            boundaries.append(len(order))
            for r in results:  # a compaction summarises what came before: it is re-read no more
                r[3] = len(order) if r[3] is None else r[3]
            continue
        if doc.get("type") == "user":
            for block in (doc.get("message") or {}).get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    body = block.get("content")
                    size = len(body) if isinstance(body, str) else sum(
                        len(str(b.get("text") or "")) for b in body or [] if isinstance(b, dict))
                    results.append([str(block.get("tool_use_id") or ""), size, len(order), None])
            continue
        if doc.get("type") != "assistant":
            continue
        msg = doc.get("message") or {}
        usage = msg.get("usage")
        mid = msg.get("id") or doc.get("requestId")
        if msg.get("model") == "<synthetic>":
            continue
        if msg.get("model") and not _is_claude(msg["model"]):
            # a local server may send no usage and no message id: still a call
            usage = usage if isinstance(usage, dict) else {}
            mid = mid or doc.get("uuid")
        if not isinstance(usage, dict) or not mid:
            continue
        if mid not in calls:
            order.append(mid)
            calls[mid] = {"usage": usage, "model": msg.get("model"), "tools": set()}
        for block in msg.get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                calls[mid]["tools"].add(block.get("id") or len(calls[mid]["tools"]))
                uses[str(block.get("id") or "")] = _what(block)
                inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                kinds[str(block.get("id") or len(kinds))] = (
                    str(block.get("name") or ""), str(inp.get("command") or "").count("fetch_source.py"),
                    _klass(block))
    row = {"calls": len(order), "tool_calls": 0, "single_tool_share": None, "input": 0,
           "cache_write": 0, "cache_write_1h": 0, "cache_read": 0, "output": 0, "thinking": 0,
           "prefix": None, "peak": 0,
           "compactions": compactions, "model": None, "cost_usd_est": 0.0}
    tool_calls = single = 0
    unpriced = False
    for mid in order:
        c = calls[mid]
        u = c["usage"]
        inp = _n(u.get("input_tokens"))
        cw = _n(u.get("cache_creation_input_tokens"))
        cr = _n(u.get("cache_read_input_tokens"))
        out = _n(u.get("output_tokens"))
        split = u.get("cache_creation") if isinstance(u.get("cache_creation"), dict) else {}
        cw1h = min(cw, _n(split.get("ephemeral_1h_input_tokens")))
        details = u.get("output_tokens_details") if isinstance(u.get("output_tokens_details"), dict) else {}
        ctx = inp + cw + cr
        row["input"] += inp
        row["cache_write"] += cw
        row["cache_write_1h"] += cw1h
        row["cache_read"] += cr
        row["output"] += out
        row["thinking"] += _n(details.get("thinking_tokens"))
        row["peak"] = max(row["peak"], ctx)
        if row["prefix"] is None:
            row["prefix"] = ctx
        row["model"] = row["model"] or c["model"]
        n = len(c["tools"])
        row["tool_calls"] += n
        if n:
            tool_calls += 1
            single += n == 1
        price = PRICES.get(family(c["model"]))
        if price is None:
            unpriced = True
        else:
            row["cost_usd_est"] += (inp * price[0] + (cw - cw1h) * price[1] + cw1h * price[2]
                                    + cr * price[3] + out * price[4]) / 1e6
    if tool_calls:
        row["single_tool_share"] = round(single / tool_calls, 2)
    total = len(order)
    spans = [(tid, size, (total if left is None else left) - before) for tid, size, before, left in results]
    heavy = sorted(((size * later, size, later, uses.get(tid, "?"))
                    for tid, size, later in spans if later > 0), reverse=True)[:HEAVY_STORED]
    row["heavy"] = [{"what": what, "chars": size, "later_calls": later,
                     "token_reads_est": int(weight / CHARS_PER_TOKEN)}
                    for weight, size, later, what in heavy]
    # What fills the context, by tool: the top additions name single
    # reads, this names the classes (the 2026-12-04 main agent's five heaviest
    # reads were 59K of its 506K conversation tokens, the rest went unnamed).
    mix: dict[str, list] = {}
    for tid, size, later in spans:
        kind = kinds.get(tid)
        slot = mix.setdefault((kind[2] if kind else uses.get(tid, "?").split(":")[0]) or "?", [0, 0, 0])
        slot[0] += 1
        slot[1] += size
        slot[2] += size * max(later, 0)
    def _visible(u: dict) -> int:
        details = u.get("output_tokens_details") if isinstance(u.get("output_tokens_details"), dict) else {}
        return max(0, _n(u.get("output_tokens")) - _n(details.get("thinking_tokens")))
    outs = [_visible(calls[mid]["usage"]) for mid in order]

    def _left(i: int) -> int:
        # A call's output is re-read up to the first compaction after it, the
        # same span a tool result rides (the 2026-12-06 audit, with four
        # compactions, showed 59.6M against about a quarter of that).
        return next((b for b in boundaries if b > i), total)
    row["context_mix"] = {
        "results": {k: {"n": n, "chars": c, "token_reads_est": int(w / CHARS_PER_TOKEN)}
                    for k, (n, c, w) in sorted(mix.items(), key=lambda kv: -kv[1][2])},
        # The agent's own visible output (tool inputs such as a written entry,
        # and text) is re-read by the calls after it. Thinking is left out: how
        # long the harness keeps it is not in the transcript.
        "own_output_token_reads_est": sum(o * max(0, _left(i) - i - 1) for i, o in enumerate(outs))}
    row["cost_usd_est"] = None if (unpriced or not _priced_run()) and not row["cost_usd_est"] else round(row["cost_usd_est"], 2)
    # The agents' own telemetry line, measured: the 2026-12-03 03:56Z
    # S3 and S4 reported bridge_fetches 0, and S2 called its 120 an estimate.
    row["telemetry"] = {"webfetch_calls": sum(1 for k, *_ in kinds.values() if k == "WebFetch"),
                        "websearch_calls": sum(1 for k, *_ in kinds.values() if k == "WebSearch"),
                        "bridge_fetches": sum(n for k, n, *_ in kinds.values() if k == "Bash")}
    return row


def has_transcripts() -> bool:
    return os.environ.get("CTIPILOT_HARNESS", "").strip().lower() != "opencode"


def locate(session: str | None, projects: Path) -> Path | None:
    """The main transcript of the session."""
    # A session that changed directory keeps a transcript per project
    # directory: the one written last is the live one.
    pattern = f"*/{session}.jsonl" if session else "*/*.jsonl"
    hits = sorted(projects.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    return hits[0] if hits else None


def _session_start(main: Path) -> datetime | None:
    for doc in _lines(main):
        when = _ts(doc.get("timestamp"))
        if when:
            return when
    return None


def scope_since(run_id: str, main: Path, root: Path, override: str | None) -> datetime | None:
    if override:
        return _ts(override)
    stamp = root / "work" / run_id / "main.started_at"
    started = _ts(stamp.read_text(encoding="utf-8").strip()) if stamp.is_file() else None
    first = _session_start(main)
    if started and first and started - first > LATE_START:
        return started
    return None


def collect(run_id: str, root: Path = ROOT, projects: Path = PROJECTS,
            session: str | None = None, since: str | None = None) -> dict | None:
    if not has_transcripts():
        return None  # the newest transcript on the machine would be another session's
    main = locate(session or os.environ.get("CLAUDE_CODE_SESSION_ID"), projects)
    if main is None:
        return None
    start = scope_since(run_id, main, root, since)
    agents = [{"name": "main", "type": "main", **measure(main, start)}]
    sub_dir = main.with_suffix("") / "subagents"
    seen: dict[str, int] = {}
    subs = []
    for path in sorted(sub_dir.glob("agent-*.jsonl")):
        row = measure(path, start)
        if not row["calls"]:
            continue
        meta_path = path.with_suffix(".meta.json")
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
        except ValueError:
            meta = {}
        name = agent_name(path, meta)
        seen[name] = seen.get(name, 0) + 1
        if seen[name] > 1:
            name = f"{name}#{seen[name]}"
        first_call = min((_ts(d.get("timestamp")) for d in _lines(path) if d.get("type") == "assistant"),
                         default=None, key=lambda t: t or datetime.max.replace(tzinfo=timezone.utc))
        subs.append((first_call or datetime.max.replace(tzinfo=timezone.utc),
                     {"name": name, "type": meta.get("agentType") or "?", **row}))
    agents += [r for _, r in sorted(subs, key=lambda x: x[0])]
    totals = {k: sum(a[k] for a in agents) for k in ("calls", "tool_calls", "input", "cache_write",
                                                       "cache_write_1h", "cache_read", "output",
                                                       "thinking", "compactions")}
    costs = [a["cost_usd_est"] for a in agents if a["cost_usd_est"] is not None]
    totals["cost_usd_est"] = round(sum(costs), 2) if costs else None
    unpriced = sorted({str(a["model"] or "an unnamed model") for a in agents if a["cost_usd_est"] is None})
    return {"run_id": run_id, "measured_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "scope_since": start.strftime("%Y-%m-%dT%H:%M:%SZ") if start else "session start",
            "prices": PRICES_NOTE if costs else f"not priced: no price for {', '.join(unpriced)}", "totals": totals, "agents": agents}


def _k(n) -> str:
    return "-" if n is None else f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.0f}K"


def render(doc: dict) -> str:
    lines = [f"usage of {doc['run_id']} (from {doc['scope_since']}, {doc['prices']})",
             f"{'agent':<18} {'calls':>5} {'tools':>5} {'1-tool':>6} {'prefix':>7} {'peak':>6} "
             f"{'cache rd':>8} {'cache wr':>8} {'out':>6} {'think':>6} {'$ est':>7}"]
    for a in doc["agents"] + [{"name": "TOTAL", "prefix": None, "peak": None,
                               "single_tool_share": None, **doc["totals"]}]:
        share = "-" if a.get("single_tool_share") is None else f"{a['single_tool_share']:.0%}"
        cost = "-" if a.get("cost_usd_est") is None else f"{a['cost_usd_est']:.2f}"
        comp = f" ({a['compactions']} compaction{'s' if a['compactions'] != 1 else ''})" \
            if a.get("compactions") and a["name"] != "TOTAL" else ""
        lines.append(f"{a['name'][:18]:<18} {a['calls']:>5} {a['tool_calls']:>5} {share:>6} "
                     f"{_k(a.get('prefix')):>7} {_k(a.get('peak')):>6} {_k(a['cache_read']):>8} "
                     f"{_k(a['cache_write']):>8} {_k(a['output']):>6} {_k(a.get('thinking')):>6} "
                     f"{cost:>7}{comp}")
    lines.append("costliest context additions (a tool result times the agent's calls after it, "
                 f"est. tokens re-read at {CHARS_PER_TOKEN} chars/token):")
    for a in doc["agents"]:
        for h in (a.get("heavy") or [])[:3 if a["name"] != "main" else HEAVY_SHOWN]:
            lines.append(f"  {a['name'][:18]:<18} {_k(h['token_reads_est']):>6}  {h['chars']:>7} chars x "
                         f"{h['later_calls']:>3} calls  {h['what']}")
    main = next((a for a in doc["agents"] if a["name"] == "main" and a.get("context_mix")), None)
    if main:
        mix = main["context_mix"]
        parts = [f"{k} {_k(v['token_reads_est'])} ({v['n']})" for k, v in list(mix["results"].items())[:8]]
        lines.append("main re-reads by class, est. tokens (results): " + ", ".join(parts)
                     + f", own output {_k(mix['own_output_token_reads_est'])}")
    return "\n".join(lines)


def facts_view(doc: dict) -> dict:
    """The compact form the retrospective's facts block carries."""
    t = doc.get("totals") or {}
    return {"cost_usd_est": t.get("cost_usd_est"), "calls": t.get("calls"),
            "cache_read_tokens": t.get("cache_read"), "cache_write_tokens": t.get("cache_write"),
            "output_tokens": t.get("output"), "thinking_tokens": t.get("thinking"),
            "cache_write_1h_tokens": t.get("cache_write_1h"), "compactions": t.get("compactions"),
            "by_agent": [{"name": a["name"], "calls": a["calls"], "single_tool_share": a["single_tool_share"],
                          "peak": a["peak"], "cache_read": a["cache_read"], "cost_usd_est": a["cost_usd_est"],
                          "heaviest": (a.get("heavy") or [{}])[0].get("what")}
                         for a in doc.get("agents") or []]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_id")
    ap.add_argument("--write", action="store_true", help="save work/<run-id>/usage.json")
    ap.add_argument("--json", action="store_true", help="print the full JSON")
    ap.add_argument("--since", help="count calls from this ISO time on")
    ap.add_argument("--session", help="session id (default: $CLAUDE_CODE_SESSION_ID)")
    ap.add_argument("--projects", default=str(PROJECTS), help=argparse.SUPPRESS)
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    if args.since and _ts(args.since) is None:
        print(f"session_usage: --since {args.since!r} is not an ISO time", file=sys.stderr)
        return 2
    root = Path(args.root)
    if not has_transcripts():
        print("session_usage: OpenCode keeps no transcript this tool reads, nothing measured")
        return 0
    doc = collect(args.run_id, root, Path(args.projects), args.session, args.since)
    if doc is None:
        print("session_usage: no session transcript in this container, nothing measured")
        return 0
    print(json.dumps(doc, indent=1) if args.json else render(doc))
    if args.write:
        work = root / "work" / args.run_id
        if not work.is_dir():
            print(f"session_usage: no work/{args.run_id}/, not written", file=sys.stderr)
            return 2
        tmp = work / "usage.json.tmp"
        tmp.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
        tmp.replace(work / "usage.json")
        print(f"session_usage: wrote work/{args.run_id}/usage.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
