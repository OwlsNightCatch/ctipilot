#!/usr/bin/env python3
"""One clock for the whole pipeline: work is due by elapsed time, never by count.

The operator changes the intel routine's schedule at will: four fires a day,
one, or a pause of days. Nothing in the repo stores a cadence. Every tool that
decides how far back to look, or whether to read a thing again, asks this
module, which knows two facts:

  the last sweep   the `started` of the newest intel run record that swept
                   (not `stood_down`), read from `runs/`. A fire that never
                   published left no record on `main`, so its window is still
                   open and the next fire takes it.
  the last read    when a fire last read a given thing without an error, from
                   that fire's committed files under `work/<run-id>/`.

Two rules follow. A window or a memory of N days grows by the length of a gap
(`stretch_days`), so a pause drops nothing out of it. A read whose subject
changes slowly is repeated once it is REREAD_HOURS old (`due`), so more fires a
day do not repeat it. A daily fire sees neither rule.

    python3 tools/cadence.py [--now YYYY-MM-DDTHH:MM:SSZ]     the next fire's window and why
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable, Iterator

ROOT = Path(__file__).resolve().parent.parent

# A slow read is repeated when the last good one is this old. Under 24, so a
# daily fire whose start drifts by an hour or two still repeats every one.
REREAD_HOURS = 20
WINDOW_FLOOR_HOURS = 24
OVERLAP_HOURS = 2

_RUN_ID = re.compile(r"^(\d{4}-\d{2}-\d{2})T(\d{2})(\d{2})Z-([a-z]+)$")


def run_time(run_id: str) -> datetime | None:
    """The minute a run id names, or None for anything that is no run id."""
    m = _RUN_ID.match(run_id or "")
    if not m:
        return None
    try:
        return datetime.strptime(f"{m[1]}T{m[2]}{m[3]}", "%Y-%m-%dT%H%M").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _stamp(value) -> datetime | None:
    try:
        return datetime.strptime(str(value or "")[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def last_sweep(now: datetime, *, kind: str = "intel", root: Path | None = None) -> dict | None:
    """{"run_id", "started"} of the newest run of `kind` that swept before `now`.
    Reads the frontmatter heads newest first and stops at the first hit."""
    runs = (root or ROOT) / "runs"
    days = sorted((d for d in runs.iterdir() if d.is_dir()), reverse=True) if runs.is_dir() else []
    for day in days:
        rows = []
        for path in day.glob(f"*-{kind}.md"):
            head = path.read_text(encoding="utf-8", errors="replace").split("\n---", 1)[0]
            if re.search(r"^stood_down:[ \t]*(?!(?:false|null|no|~)?[ \t]*$)\S", head, re.M | re.I):
                continue  # any reason counts (`stood_down: duplicate-audit`)
            m = re.search(r"^started:\s*[\"']?([0-9TZ:-]+)", head, re.M)
            at = _stamp(m[1]) if m else run_time(path.stem)
            if at is not None and at < now:
                rows.append((at, path.stem))
        if rows:
            at, run_id = max(rows)
            return {"run_id": run_id, "started": at.strftime("%Y-%m-%dT%H:%M:%SZ")}
    return None


def window(now: datetime, last: dict | datetime | None) -> dict:
    """PD-7's numbers from the last sweep (`last_sweep`, or a time from
    `last_good`). No anchor, or one that does not parse, means a 24 h gap."""
    last = {"started": last.strftime("%Y-%m-%dT%H:%M:%SZ")} if isinstance(last, datetime) else last or {}
    then = _stamp(last.get("started"))
    gap = max(0, round((now - then).total_seconds() / 3600)) if then else 24
    return {"anchor": last.get("run_id") if then else None, "gap_hours": gap,
            "window_hours": max(WINDOW_FLOOR_HOURS, gap + OVERLAP_HOURS),
            "developing_window_hours": max(72, gap + 24)}


def stretch_days(days: int, now: datetime, *, root: Path | None = None) -> int:
    """`days`, plus every day of the gap before this fire past the first. A
    memory of 14 days then still holds what it held at the last sweep."""
    gap = window(now, last_sweep(now, root=root))["gap_hours"]
    return int(days) + max(0, -(-(gap - 24) // 24))


def due(last_read: datetime | None, now: datetime, every_hours: float = REREAD_HOURS) -> bool:
    """Whether a slow read is due: never made, or `every_hours` old."""
    return last_read is None or now - last_read >= timedelta(hours=every_hours)


def earlier_fires(run_id: str, now: datetime, *, root: Path | None = None,
                  hours: float | None = None) -> Iterator[tuple[datetime, Path]]:
    """(start, work directory) of the intel fires before this one, newest
    first, at most `hours` back when given. Audits are left out: they re-read
    to check the fires, so their reads never stand in for a fire's."""
    work = (root or ROOT) / "work"
    rows = []
    for d in work.iterdir() if work.is_dir() else []:
        at = run_time(d.name)
        if at is None or not d.name.endswith("-intel") or d.name == run_id or at >= now:
            continue
        if hours is None or at >= now - timedelta(hours=hours):
            rows.append((at, d))
    return iter(sorted(rows, reverse=True))


def last_good(run_id: str, now: datetime, ok: Callable[[Path], bool], *,
              root: Path | None = None) -> datetime | None:
    """When the newest earlier intel fire whose work directory passes `ok` ran."""
    return next((at for at, d in earlier_fires(run_id, now, root=root) if ok(d)), None)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--now", help="UTC ISO 8601 Z, default the container clock")
    args = ap.parse_args(argv)
    now = _stamp(args.now) if args.now else datetime.now(timezone.utc)
    if now is None:
        ap.error("--now takes YYYY-MM-DDTHH:MM:SSZ")
    w = window(now, last_sweep(now))
    print(f"last sweep {w['anchor'] or 'none on record'} · gap {w['gap_hours']} h · window_hours "
          f"{w['window_hours']} · developing_window_hours {w['developing_window_hours']} · "
          f"the 14-day memories hold {stretch_days(14, now)} days")
    return 0


if __name__ == "__main__":
    sys.exit(main())
