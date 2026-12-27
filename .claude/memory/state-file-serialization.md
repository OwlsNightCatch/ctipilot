---
name: state-file-serialization
description: Derive JSON serialization format from the live file before dumping — the stated canonical has flipped twice; only the procedure holds
type: project
---

# State-file serialization — the procedure, not a constant

**Use `tools/state_edit.py` for `sources/sources.json` and `state/cves_seen.json`** (`cve`, `source`, `source-add`, `ledger`, `promote`, `check`). It edits inside the record and keeps the rest of the file byte for byte. The text edits below are what it does for you. They matter only when you change that tool, or a JSON file it does not cover.

A re-dump of `sources/sources.json` / `state/cves_seen.json` with the wrong `indent`/`ensure_ascii` flips every line (~6700-line churn diff). The canonical format has flipped at least twice on `main`, so **never trust a remembered constant — derive it from the live file every time**:

1. `head -3 <file> | cat -A` — read the indentation; check the last byte for a trailing newline; check whether non-ASCII is escaped.
2. Load, mutate in place (bump `last_successful_fetch`, append notes), dump matching what you saw.
3. `git diff --stat <file>` — a bookkeeping bump touches tens of lines, never the whole file. Whole-file churn ⇒ redump with the right flags. (A 2026-08-28 session caught an 8510-line churn this way and redumped to 8 lines.)

**2026-12-27:** `state/watch_snapshots.json`, `claim_readings.json`, `threat_memory.json` and `audit_results.json` have one format, `dump` in `tools/work_state.py` (sorted keys, one record a line). They hold what tools remember beyond the 14 days of `work/`. Never edit them by hand: `python3 tools/prune_work.py --save` refills them from the folders that exist. A tool that wants to remember more than 14 days needs such a file, because an old folder of `work/` is gone from the tree.

`notes` is append-only (`| YYYY-MM-DD …`). `state/source_health.json` is regenerated wholesale by its tool — a large diff there is expected.

**2026-10-08:** `sources/sources.json` no longer round-trips through any single `json.dumps` setting (some records carry literal non-ASCII, most escaped), so a load/dump rewrites ~1,200 lines. Edit it textually instead: regex a record's `"id": "<id>",` block (keys are alphabetical, so `last_successful_fetch`, `status`, `fetch_method` and `notes` sit after the id within the record) and insert new candidates before `\n ],\n "statuses"`. `state/cves_seen.json` still round-trips exactly at `indent=1, ensure_ascii=True` plus a trailing newline.

Two authoring traps found the same day: an entry slug must match `^[a-z0-9][a-z0-9-]{0,59}$` (the 60-character cap FAILs the gate, so name the file before writing it), and the run record is read by the site's own restricted YAML parser, which rejects `yaml.dump`'s default unindented block sequences (`list item inside a mapping block`); dump with a Dumper whose `increase_indent` forces `indentless=False` and `default_flow_style=None`.

**2026-11-03:** `state/cves_seen.json` also mixes key orders per record (older records `id, title, primary_source_url, first_seen, last_seen`, newer ones sorted), so a load/dump rewrites hundreds of lines. Bump `last_seen` and append new records by text edit inside the record block, then `git diff --stat` (this fire: 12 bumps and 5 appended records, 48 insertions). `sources.json` bookkeeping for 73 sources the same way: regex the three counters inside each `{ ... }` block, append candidate blocks before the closing `]`.
