# Spawn brief — S1 (Active threats & vulns)

1. **Run:** 2026-12-04T0355Z-intel · today is 2026-12-04, now 2026-12-04T03:55Z (UTC, clock verified against network date) · `window_hours` = 26 (gap 24 h; developing_window_hours = 72).
2. **Domain:** S1 — Active threats & vulns. Slice: `work/2026-12-04T0355Z-intel/slice.S1.md` (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. **Dedup:** `work/2026-12-04T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL> …` for any candidate; entity names through `python3 tools/coverage_lookup.py entity "<name>"`.
4. **Ledgers:** `work/2026-12-04T0355Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-04T0355Z-intel/claimed.tsv` via `python3 tools/claim.py 2026-12-04T0355Z-intel S1 …`. Body cache on through `fetch_source.py --run 2026-12-04T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-04T0355Z-intel S1`.
5. **Watchlist tasking:** products (the profile configures no product watchlist: the sweep is a no-op, send the line anyway).
6. **Extras for this fire:**
- KEV window row needing primary-sourcing and a disposition: CVE-2026-87887 Acronis Backup (Incorrect Authorization, KEV-listed 2026-12-03, NOT COVERED in the store). Read the Acronis security advisory for affected/fixed builds and any exploitation statement; `python3 tools/fetch_source.py --run 2026-12-04T0355Z-intel cisa-kev CVE-2026-87887` for the KEV record.
- Revision-watch changes close slice.S1.md: triage each as an update-of candidate against the entry that cites it.
- Scheduled multi-product releases in the window: every exploited, publicly disclosed or pre-auth CVSS ≥ 9.0 CVE gets a disposition from the vendor's own structured table.
- Last fire's borderline-drops worth one cheap re-check only if the slice surfaces news: Joomla core (reopen: exploitation/PoC/KEV), Devolutions Server DEVO-2026-0048 (reopen: exploitation/PoC), Fortra GoAnywhere CVE-2026-18543, Arista/Node.js/Samba scheduled-release heads-ups (Arista bulk advisories 2026-12-08, Node.js on/after 2026-12-09, Samba 2026-12-10: not yet due).
