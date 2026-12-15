# Spawn brief — S3

1. **Run:** 2026-12-15T0355Z-intel · today 2026-12-15, now 2026-12-15T03:55:58Z (UTC) · window_hours 26 · developing_window_hours 72 (gap 24 h from 2026-12-14T0355Z-intel).
2. **Domain:** S3 — Research & reporting · slice: work/2026-12-15T0355Z-intel/slice.S3.md (records with tier, lookback, recipe notes, the probe's unseen in-window items).
3. **Dedup:** work/2026-12-15T0355Z-intel/prior_coverage_brief.research.md first, then `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|url>…` for any candidate; entity names through `coverage_lookup.py entity`. Never read prior_coverage.json or entities/registry.yaml.
4. **Ledgers:** work/2026-12-15T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-15T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-15T0355Z-intel S3 "<key>" "<title>"` before drilling). Body cache via `python3 tools/fetch_source.py --run 2026-12-15T0355Z-intel …`. Close with `python3 tools/findings_close.py 2026-12-15T0355Z-intel S3`. Findings file: work/2026-12-15T0355Z-intel/findings.S3.yaml.
5. **Watchlist tasking:** none
6. **Extras for this fire:** slice.S3.md closes with English headlines naming the window's most-carried threat names (14 headlines, 10 names): triage them against the coverage brief. Re-check (borderline-drop): TDGate (Cyfar, Field Effect) — reopen on a Swiss or European public-sector TDGate victim; Group-IB report on AI agents and banks — reopen on a readable report with a technique the store lacks. Flag ANNUAL REPORT — {name} per PD-9.
