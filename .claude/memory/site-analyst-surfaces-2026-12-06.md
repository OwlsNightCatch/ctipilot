---
name: Analyst surfaces added 2026-12-06
description: Contracts behind the browser watch list, timeline.json, /hunt/, per-entry layer and STIX, window layers, the /misp/ feed and the /ops/ cost table, and what must not be confused with them
type: project
---

Added in the 2026-12 platform review. Normative text: site/README.md, docs/pipeline.md, docs/architecture.md.

- **Browser watch list is not the org watchlist.** The reader's watch list lives in localStorage (`cti-watch`, `[{key,label}]`) and matches an entry on its entities, its resolved product keys and its CVE ids (`entry_watch_keys`). It is a reader feature. The operator directive of 2026-12-04 to keep the watchlist empty concerns `config/org-profile.yaml` watchlists, which are composed into the prompts. Never fill the config watchlist because the browser feature exists, and never remove the browser feature because of that directive.
- **briefbook.json stays the Phase 7 contract.** The landing fetches `data/timeline.json` (briefbook without card and run html, about a quarter of the transfer). `publish_run.py live` polls briefbook.json, so it is never slimmed or renamed.
- **/hunt/ and data/hunts.json** list the main analysis's Detection line (and Triage line, null when absent) of every entry whose `entry_last_changed_at` is in the last 30 days, by priority then newest. Corrections count because a corrected Detection line matters to a detection engineer.
- **Per-entry files beside each permalink:** `attack-layer.json` (entries that map a technique) and `stix.json` (the report and its reference closure). Neither goes into the build manifest's hash map, one per entry would bloat it.
- **/attack/ window layers** (`layer-7d.json`, `layer-30d.json`, `layer-all.json`) are anchored to `reference_ts`, the latest run time, not the wall clock, so a rebuild without new content writes identical files.
- **/misp/ feed** (`site/misp_model.py`): one event per entry under the uuid of its STIX report id, knowledge attributes only (CVE, links, guidance text), every attribute `to_ids: false`. Never add an indicator type or set `to_ids` true: the store is IOC-free and a MISP consumer would push such values to blocklists. Only `misp/manifest.json` enters the build manifest's hash map.
- **/ops/ Cost** reads each retrospective's `facts.usage` and the run record's first verifier iteration. `retro.py digest` prints the same verifier load per fire (v4.81). The audit compares busy fires' first-pass truth counts and never narrows the verifier scope to lower them.

Added 2026-12-07 (live-site review):

- **`sources_changed[].change` is free text** in the run records, so `/ops/` files each row under a kind by its opening words (`_source_change_kind`). About two thirds are fetch-state bookkeeping (last successful fetch, quiet and failure counters): the panel folds them into one line and the run log's Src delta counts only the real edits. Never tally the raw strings again, and never make the record keys a controlled vocabulary just for the panel.
- **CVE titles** in `state/cves_seen.json` run long (297 of 1,810 over 180 characters on 2026-12-07). The index clips at `CVE_INDEX_TITLE_CHARS` with the whole title in the tooltip and the row's `data-cve-haystack`, which the filter reads. `state_edit.py cve` prints a note (never a refusal) over `TITLE_CHARS`; keep the two numbers equal.
- **Verification badges** go through `verification_flag_badges` on the entity page, the entities index and the topics list: the single-source family folds into one "incl. single-source" badge. A flag is "at least one referencing entry", never a verdict on the record.
- **The daily archive counts a day's changelog records** (`updates_by_day`), so a day with updates and no new finding is not a "Quiet window", and a routine-only day leads with its finding.
- **Trends' New entities** leaves out products, policies and trends (one incident's plugins filled it). Most active keeps products.

**Why:** these were built for the Tier 2/3 audience and the operator's token-cost concern. Their contracts are easy to break from a session that only reads build.py.

**How to apply:** when editing the landing payload, the publish poll, the watchlist config or the per-entry outputs, check this note first.
