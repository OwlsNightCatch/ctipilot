---
name: state-file-serialization
description: Open before writing a JSON file with a script or editing a file under state/ by hand
type: feedback
area: operations
---

# Writing state files

## Rules

- **Before you dump a JSON file that no tool writes, derive its format from the live file:** the indentation, the final newline, whether non-ASCII is escaped. Then load, change in place and dump the same way. Why: a wrong setting rewrites every line (about 6,700 lines once), and the format has changed more than once, so no remembered value holds.
- **After the write, check `git diff --stat <file>`.** A bookkeeping change touches tens of lines, never the whole file.
- **Never edit `state/watch_snapshots.json`, `state/claim_readings.json`, `state/threat_memory.json` or `state/audit_results.json` by hand.** `python3 tools/prune_work.py --save` refills them from the folders under `work/` that exist.

## Facts

- A large diff of `state/source_health.json` is expected: its tool writes the whole file anew.

## Recorded elsewhere

- [tools/state_edit.py](../tools/state_edit.py): edits `sources/sources.json` and `state/cves_seen.json` and keeps the rest of the file byte for byte.
- [tools/work_state.py](../tools/work_state.py) and [0077](../docs/adr/0077-work-folders-keep-14-days-and-state-keeps-what-later-fires.md): what state keeps beyond the 14 days of `work/`.
