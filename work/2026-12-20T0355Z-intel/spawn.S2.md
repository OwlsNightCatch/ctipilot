# Spawn brief — S2

1. Run id: `2026-12-20T0355Z-intel` · today: 2026-12-20 (Sunday), fire started 2026-12-20T03:55:40Z · `window_hours` = 26 · `developing_window_hours` = 72.
2. Domain: S2 — Home region & sector. Slice: `work/2026-12-20T0355Z-intel/slice.S2.md` (opens with your mission; records carry tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: `work/2026-12-20T0355Z-intel/prior_coverage_brief.research.md` (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-20T0355Z-intel <CVE…|"name"|url>` per candidate; entity names through `coverage_lookup.py entity "<name>"`. Never read `prior_coverage.json` or `entities/registry.yaml`.
4. Shared ledgers: `work/2026-12-20T0355Z-intel/url-liveness.tsv` (WebFetch reads only) and `work/2026-12-20T0355Z-intel/claimed.tsv` (claim every story with `python3 tools/claim.py 2026-12-20T0355Z-intel S2 "<key>" "<title>"` before drilling). Body cache via `fetch_source.py --run 2026-12-20T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-20T0355Z-intel S2`.
5. Watchlist tasking: sector-lens (public-sector, Switzerland: federal, cantonal, communal; apply the standing policy/regulatory watch of your definition)
6. Domain extras for this fire:
   - The press sweep (home-country incident headlines per language) is at the end of slice.S4.md and `slice.S2.md` points at it; S4 triages the incident items, you take home-region CERT/regulator/policy items and any Swiss public-body story the press sweep shows that S4 does not claim (claim first).
   - Re-checks of last fire's borderline drops: Neuchâtel renewed shutdown of 2026-12-18 — reopen when ne.ch or a second outlet names the flaw (`news-search "Neuchâtel cyberattaque" --langs fr --days 4 --resolve`). Schaffhausen 112/117/118 outage — reopen when the canton or police name a cyber cause. ANSSI key-size floors / Chrome P-256 stop 2027-03-15 — reopen on a Swiss authority or CA notice.
