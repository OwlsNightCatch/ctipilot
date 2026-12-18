# Spawn brief — S2 (Home region & sector)

1. Run id: 2026-12-18T0355Z-intel · today is 2026-12-18, now 2026-12-18T03:55:44Z (UTC, verified against an external Date header) · window_hours=26 · developing_window_hours=72 (previous intel fire 2026-12-17T0355Z-intel, gap 24 h).
2. Domain: S2 — Home region & sector. Slice: work/2026-12-18T0355Z-intel/slice.S2.md (records with tier, lookback, recipe notes and the probe's unseen in-window items).
3. Dedup: work/2026-12-18T0355Z-intel/prior_coverage_brief.research.md (read before fetching); `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE…> "<name>" <url>` for any candidate; `coverage_lookup.py entity "<name>"` for names. Never the full prior_coverage.json or entities/registry.yaml.
4. Shared ledgers: work/2026-12-18T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-18T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-18T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-18T0355Z-intel S2`. Findings go to work/2026-12-18T0355Z-intel/findings.S2.yaml.
5. Watchlist tasking: sector-lens (public sector, Switzerland: federal/cantonal/communal; apply the lens and sweep the standing policy/regulatory watch)
6. Extras for this fire:
   - The press sweep (home-country incident headlines, DE/FR/IT) closes slice.S4.md; slice.S2.md points at it. S2 owns the policy watch (NCSC.ch/BACS, ISG, NIS2/CRA, e-ID/e-government, CoE cybercrime, sanctions/law-enforcement).
   - Borderline-drop re-checks (reopen conditions): Europol Operation Dystopia (reopen when the release body is readable; try `extract`, the Swiss Attorney General (BA) and Eurojust releases); Pendlock (reopen on a Swiss or DACH victim or confirmed vector; one news-search); Matrix42 incident (reopen on Matrix42's own notice, a second outlet or a Swiss/public-sector customer; one news-search).
