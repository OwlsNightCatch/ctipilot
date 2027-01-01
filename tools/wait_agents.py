#!/usr/bin/env python3
"""Block until a fire's sub-agents return or stall, then say which.

    python3 tools/wait_agents.py <run-id> <name>… [--max-wait 540] [--stall-minutes 60]

Run it as a foreground Bash call with `timeout: 600000`. The harness moves a
foreground `Agent` call to the background after about two minutes, so the
spawning turn gets its tool results back while the agents still run. Ending
the turn to wait for their completion notices costs a stop-hook turn each
time. This command waits instead, inside one tool call.

A name is what the agent writes its markers under: `S1` … `S5`, `DR1`, `G2`,
`T1` for research agents (`<name>.ended_at`, `findings.<name>.yaml`), and
`verify.iter3` or `verify.iter3.s2` for verifier passes
(`verify.<tag>.ended_at`, `verification.<tag>.md`), and `truth-TA` for the
audit's truth passes (`truth-TA.ended_at`, `truth-TA.yaml`). An agent has

  returned  its `<name>.ended_at` exists and is newer than its last spawn
            brief (a continuation writes a new brief and re-stamps). The
            line says whether its output file is there too: a return
            without it is a return in error (cti-run.md Phase 2 gives the
            domain its one continuation).
  stalled   no file carrying its name under work/<run-id>/ changed for
            `--stall-minutes` (guard #2: stop waiting, keep what it left).
  running   anything else. Its newest progress line is shown.

Exit 0 when no agent is still running (every one returned or stalled), 3
when `--max-wait` seconds passed with agents still running: call it again.
2 on a usage error. Stdlib only, read-only.

Without `--stall-minutes` the rule is 60 minutes, or what CTIPILOT_STALL_MINUTES
says: a runner with slow inference sets it once for the launcher
(tools/fire.py) and for this command. An option on the command line wins.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POLL_SECONDS = 15


def _token(name: str) -> str:
    return name[len("verify."):] if name.startswith("verify.") else name


def _expected_output(name: str) -> str:
    if name.startswith("verify."):
        return f"verification.{_token(name)}.md"
    if name.startswith("truth-"):  # the audit's truth passes (quality-audit.md Phase 1)
        return f"{name}.yaml"
    return f"findings.{name}.yaml"


def _own_files(work: Path, name: str) -> list[Path]:
    """Files under the run's work directory whose name carries the agent's
    token as whole dot-separated components (`S1` matches `S1.progress` and
    `findings.S1.yaml`, never `S10.progress`)."""
    pat = re.compile(r"(^|\.)" + re.escape(_token(name)) + r"(\.|$)")
    return [p for p in work.iterdir() if p.is_file() and pat.search(p.name)]


def _last_line(path: Path) -> str:
    try:
        lines = [ln.strip() for ln in path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
    except OSError:
        return ""
    return lines[-1][:140] if lines else ""


def _ago(seconds: float) -> str:
    m = int(seconds // 60)
    return f"{m} min" if m < 120 else f"{m // 60} h {m % 60} min"


def status(work: Path, name: str, stall_s: float, now: float) -> tuple[str, str]:
    """(state, one-line description) for one agent."""
    ended = work / f"{name}.ended_at"
    files = _own_files(work, name)
    # A continuation re-uses the name and re-stamps `.ended_at`: a brief
    # written after the last stamp means the agent was spawned again.
    briefed = max((p.stat().st_mtime for p in files if p.name.startswith("spawn.")), default=0.0)
    if ended.is_file() and ended.stat().st_mtime >= briefed - 1:
        out = work / _expected_output(name)
        when = _last_line(ended) or "?"
        if out.is_file():
            return "returned", f"{name}: returned {when}, {out.name} written"
        return "returned", (f"{name}: returned {when} WITHOUT {out.name} "
                            "(a return in error, not an empty one)")
    if not files:
        return "running", f"{name}: no file under its name yet"
    newest = max(files, key=lambda p: p.stat().st_mtime)
    idle = now - newest.stat().st_mtime
    if idle >= stall_s:
        return "stalled", (f"{name}: STALLED, no write for {_ago(idle)} "
                           f"(last {newest.name}). Stop waiting, keep what it left on disk")
    progress = work / (f"{name}.progress")
    note = _last_line(progress) if progress.is_file() else ""
    return "running", f"{name}: running, last write {_ago(idle)} ago" + (f" · {note}" if note else "")


STALL_MINUTES = 60.0  # guard #2
STALL_VAR = "CTIPILOT_STALL_MINUTES"


def stall_default() -> float:
    """The stall rule when the command line gives none: the runner's setting, else 60 minutes."""
    raw = os.environ.get(STALL_VAR, "").strip()
    if not raw:
        return STALL_MINUTES
    try:
        value = float(raw)
    except ValueError:
        value = 0.0
    if not 0 < value < float("inf"):
        print(f"wait_agents: {STALL_VAR} is no number of minutes above 0, the rule stays {STALL_MINUTES:g} minutes", file=sys.stderr)
        return STALL_MINUTES
    return value


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("run_id")
    ap.add_argument("names", nargs="+", help="agent names: S1, DR2, G1, truth-TA, verify.iter2, verify.iter2.s1 …")
    ap.add_argument("--max-wait", type=int, default=540,
                    help="seconds to wait before exiting 3 with agents still running (default 540)")
    ap.add_argument("--stall-minutes", type=float, default=stall_default(),
                    help=f"inactivity after which an agent counts as stalled (default 60 or {STALL_VAR}, guard #2)")
    args = ap.parse_args(argv)
    work = ROOT / "work" / args.run_id
    if not work.is_dir():
        print(f"wait_agents: work/{args.run_id}/ does not exist", file=sys.stderr)
        return 2
    deadline = time.time() + max(0, args.max_wait)
    stall_s = args.stall_minutes * 60
    while True:
        now = time.time()
        rows = [status(work, n, stall_s, now) for n in args.names]
        running = [n for n, (s, _) in zip(args.names, rows) if s == "running"]
        if not running or now >= deadline:
            break
        time.sleep(min(POLL_SECONDS, max(1.0, deadline - now)))
    stamp = datetime.now(timezone.utc).strftime("%H:%MZ")
    for _, line in rows:
        print(line)
    if running:
        print(f"wait_agents {stamp}: still running {' '.join(running)} after {args.max_wait} s. "
              "Call again (foreground, timeout 600000), do not end the turn.")
        return 3
    stalled = [n for n, (s, _) in zip(args.names, rows) if s == "stalled"]
    print(f"wait_agents {stamp}: none running"
          + (f", stalled: {' '.join(stalled)}" if stalled else ", all returned"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
