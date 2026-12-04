# Spawn brief — S2 (Home region & sector)

1. **Run:** 2026-12-04T0355Z-intel · today is 2026-12-04, now 2026-12-04T03:55Z (UTC, clock verified against network date) · `window_hours` = 26 (gap 24 h; developing_window_hours = 72).
2. **Domain:** S2 — Home region & sector. Slice: `work/2026-12-04T0355Z-intel/slice.S2.md` (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. **Dedup:** `work/2026-12-04T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-04T0355Z-intel <CVE|name|URL> …` for any candidate; entity names through `python3 tools/coverage_lookup.py entity "<name>"`.
4. **Ledgers:** `work/2026-12-04T0355Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-04T0355Z-intel/claimed.tsv` via `python3 tools/claim.py 2026-12-04T0355Z-intel S2 …`. Body cache on through `fetch_source.py --run 2026-12-04T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-04T0355Z-intel S2`.
5. **Watchlist tasking:** sector-lens (public-sector, Switzerland; run the standing policy/regulatory watch, window under 26 h: check what moved since the previous fire with news-search --days 1).
6. **Extras for this fire:**
- Re-check with one news-search each (reopen conditions): NoName057(16) and the OSCE ministerial council in Lugano (3-4 December; reopen on a BACS advisory or a NoName claim naming a Swiss target); Swiss wastewater plant office-network intrusion (20 Minuten 2026-12-03; reopen on a stated access vector or technique, a BACS or cantonal police statement); BACS weekly review and any new BACS/NCSC publication since 2026-12-03.
- Swiss cantonal and communal public-body incidents (ransomware, data leaks, defacement, DDoS) of the window through news-search --langs de,fr,it --country CH.
