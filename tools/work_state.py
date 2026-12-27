#!/usr/bin/env python3
"""What later fires still need from an older folder under work/, kept in state/ (v4.167).

`work/` keeps 14 days (tools/prune_work.py). Five readers remember longer. Each
of them keeps what it needs in a file under state/:

    file                         owner              what it holds
    state/watch_snapshots.json   revision_watch.py  the newest snapshot of each watched page
    state/legacy_review.json     legacy_review.py   which audit answered an entry, and its last verdict on it
    state/audit_results.json     run_summary.py     truth-pass verdicts of audits whose record has no count,
                                                    the settled claims each audit sampled, and the claims
                                                    a fire changed that no pass has read since
    state/claim_readings.json    claim_ledger.py    who read a claim ok, against which text of its page
    state/threat_memory.json     threat_model.py    when a fire last searched a name or asked a question

An owner has two functions. `fold_work(folders)` returns (its file as it stands,
the same file with those folders folded in) and writes nothing. `save_work(folders)`
writes the second one. Folding is idempotent: a folder counted twice changes
nothing. Every reader takes its file first and then the folders still there. A
fire folds the folders BEFORE its own, so a second call in one fire compares
with the fire before it and not with itself.

    python3 tools/prune_work.py --save      # fold every folder into all five

The four files that are new here have one format (`dump`): sorted keys, one
record a line, so that a changed record is a changed line. Stdlib only.
"""
from __future__ import annotations

import importlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

WATCH = "state/watch_snapshots.json"
LEGACY = "state/legacy_review.json"
RESULTS = "state/audit_results.json"
READINGS = "state/claim_readings.json"
MEMORY = "state/threat_memory.json"
OWNERS = ((WATCH, "revision_watch"), (LEGACY, "legacy_review"), (RESULTS, "run_summary"),
          (READINGS, "claim_ledger"), (MEMORY, "threat_model"))
FILES = (WATCH, RESULTS, READINGS, MEMORY)      # the files in the format of `dump`

RUN_ID_RE = re.compile(r"^\d{4}-\d\d-\d\dT\d{4}Z-(?:intel|audit)$")


def dump(doc: dict) -> str:
    """The one text of a document: sorted keys, one record a line."""
    parts = []
    for key in sorted(doc):
        value = doc[key]
        if isinstance(value, dict) and value:
            rows = ",\n".join(f"  {json.dumps(k, ensure_ascii=False)}: "
                              + json.dumps(value[k], ensure_ascii=False, sort_keys=True, separators=(", ", ": "))
                              for k in sorted(value))
            parts.append(f" {json.dumps(key)}: {{\n{rows}\n }}")
        else:
            parts.append(f" {json.dumps(key)}: {json.dumps(value, ensure_ascii=False)}")
    return "{\n" + ",\n".join(parts) + "\n}\n"


def load(path: Path, *names: str) -> dict:
    """The document with its records under `names`, empty where the file is
    absent. A file that does not parse stops the caller: an empty memory in its
    place would be written back over it."""
    doc = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return {"schema": 1, **{n: {} for n in names}, **doc}


def write(path: Path, text: str) -> bool:
    """Whole or not at all. False when the file already says this."""
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)
    return True


def run_folders(root: Path = ROOT, before: str = "") -> list[Path]:
    """The folders of fires and audits, oldest first, up to the run `before`."""
    work = root / "work"
    return sorted(d for d in (work.iterdir() if work.is_dir() else [])
                  if RUN_ID_RE.match(d.name) and d.is_dir() and (not before or d.name < before))


def holds(saved, folded) -> bool:
    """Whether everything in `folded` stands in `saved`. What `saved` has beyond
    it (a claim whose text changed since, an expired name) is no gap."""
    if isinstance(folded, dict) and isinstance(saved, dict):
        return all(holds(saved[k], v) if k in saved else v == {} for k, v in folded.items())
    return saved == folded


def cut_readings(rows: list[list]) -> list[list]:
    """A claim's rows in state/claim_readings.json, newest first, up to the newest
    one that was not ok (tools/claim_ledger.py `_pack`). Here because the merge on
    a bare runner needs it too."""
    rows = sorted(rows, key=lambda r: r[0], reverse=True)
    stop = next((i + 1 for i, r in enumerate(rows) if len(r) == 1), len(rows))
    return rows[:stop]


def gaps(folders: list[Path]) -> list[tuple[str, str]]:
    """(state file, the newest of these folders it lacks) for every file that
    does not hold what they say."""
    out = []
    folders = [f for f in folders if RUN_ID_RE.match(f.name)]
    for path, module in OWNERS:
        fold = importlib.import_module(module).fold_work
        if folders and not holds(*fold(folders)):
            out.append((path, next((f.name for f in sorted(folders, reverse=True) if not holds(*fold([f]))),
                                   folders[-1].name)))
    return out


def save(folders: list[Path]) -> list[tuple[str, bool]]:
    """Fold these folders into every file. [(state file, whether it changed)]"""
    return [(path, importlib.import_module(module).save_work(folders)) for path, module in OWNERS]
