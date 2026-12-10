# Spawn brief — S3

1. **Run:** `2026-12-10T0355Z-intel` · today is 2026-12-10, now 2026-12-10T04:00Z (UTC; the clock was cross-checked against an external Date header).
   `window_hours` = 74 · `developing_window_hours` = 96 · `gap_hours` = 72 (catch-up window: the signal of three days, worked exploitation-first; previous intel fire 2026-12-07T0356Z).
2. **Domain:** S3 — Research & reporting
   **Slice:** `work/2026-12-10T0355Z-intel/slice.S3.md` (JSON twin `slice.S3.json`).
3. **Dedup:** `work/2026-12-10T0355Z-intel/prior_coverage_brief.research.md` (read it before fetching), `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel …` for any candidate, `coverage_lookup.py entity` for names. Never `prior_coverage.json` or `entities/registry.yaml`.
4. **Ledgers:** `work/2026-12-10T0355Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-10T0355Z-intel/claimed.tsv` (claim with `tools/claim.py` before drilling). Body cache on through `fetch_source.py --run 2026-12-10T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-10T0355Z-intel S3`.
5. **Watchlist tasking:** none
6. **Extras for this fire:**
   - **Catch-up:** the slice hands you every research record the probe could not read, each over its own lookback. Triage titles before drilling; claim before drilling.
   - **Backlog row to primary-source:** US officials say China-linked actors probably breached several US government systems (CIA unclassified open-source analysis system, FBI NCIC, USDA; NGA and ODNI also reported) and the reporting names the "ARTEX" framework — reported by the New York Times and relayed 2026-12-06. Find the NYT article (read its date and what it states) and any vendor research on ARTEX; report what is established (who, what was taken, whether ARTEX touched every system) and whether any transferable TTP or detection concept exists. Also use the `[covered? …]` marks already in the slice.
   - **Re-checks of last fire's borderline drops:** AWS MadPot 12-month review (reopen only if AWS names the products and CVEs behind the 800 % figure or a Swiss/European public-sector AI endpoint is reported hit), Nokia Threat Intelligence Report 2026 (reopen only on a European carrier incident touching public administration named in the report, or a CVE with a patch/exploitation signal for the Linux kernel flaws it mentions). A reopened item is the primary read, not the press release.
   - Annual/quarterly reports: flag `ANNUAL REPORT — {name}` per PD-9.
