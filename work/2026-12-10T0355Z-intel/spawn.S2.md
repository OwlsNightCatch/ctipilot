# Spawn brief — S2

1. **Run:** `2026-12-10T0355Z-intel` · today is 2026-12-10, now 2026-12-10T04:00Z (UTC; the clock was cross-checked against an external Date header).
   `window_hours` = 74 · `developing_window_hours` = 96 · `gap_hours` = 72 (catch-up window: the signal of three days, worked exploitation-first; previous intel fire 2026-12-07T0356Z).
2. **Domain:** S2 — Home region & sector
   **Slice:** `work/2026-12-10T0355Z-intel/slice.S2.md` (JSON twin `slice.S2.json`).
3. **Dedup:** `work/2026-12-10T0355Z-intel/prior_coverage_brief.research.md` (read it before fetching), `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel …` for any candidate, `coverage_lookup.py entity` for names. Never `prior_coverage.json` or `entities/registry.yaml`.
4. **Ledgers:** `work/2026-12-10T0355Z-intel/url-liveness.tsv` (WebFetch reads only), `work/2026-12-10T0355Z-intel/claimed.tsv` (claim with `tools/claim.py` before drilling). Body cache on through `fetch_source.py --run 2026-12-10T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-10T0355Z-intel S2`.
5. **Watchlist tasking:** sector-lens (public-sector, Switzerland: federal, cantonal and communal administrations, emergency services, Armed Forces, civil protection, their suppliers)
6. **Extras for this fire:**
   - Catch-up window: three days of Swiss/DACH/EU public-sector signal. Run the standing policy watch (NCSC.ch/BACS, ISG, NIS2/CRA, e-ID and cantonal digitalisation, sanctions/law enforcement) over the whole `window_hours`, one OR-joined `news-search` per language with `--days 4`.
   - **Re-checks of last fire's borderline drops** (reason and reopen condition: `coverage_lookup.py check $RUN_ID "<subject>"`): (a) Chrome distrust of P-256 CA keys from 2027-03-15 / OpenAI-Anthropic cryptography statement — reopen only on a Swiss public CA or federal site chain shown to use such a key, or a BACS deadline; one `news-search` for BACS/NCSC + the topic is enough; (b) UNHCR iRHIS statement of 2026-12-04 — a readable primary or a second source (the page was walled last fire; try `extract`, then WebFetch with the outbound-links template once).
   - **Open backlog row, Swiss wastewater plant** (office network compromised for months, found after a cantonal police warning in mid-August 2026 via fedpol/Interpol): search DE/FR for any newer detail (operator, canton, access path, behaviour); report only a new fact.
