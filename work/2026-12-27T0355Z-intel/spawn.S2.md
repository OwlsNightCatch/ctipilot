Run id: 2026-12-27T0355Z-intel. Today is 2026-12-27T03:55:56Z (UTC, Sunday 27 December 2026). window_hours: 26. developing_window_hours: 72.
Domain: S2, home region and sector
Slice: work/2026-12-27T0355Z-intel/slice.S2.md (your records, unseen in-window items, extra duties at its end).
Dedup: read work/2026-12-27T0355Z-intel/prior_coverage_brief.research.md before fetching; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-27T0355Z-intel "<CVE|name|url>"`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-27T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-27T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache: `python3 tools/fetch_source.py --run 2026-12-27T0355Z-intel ...`. Close with `python3 tools/findings_close.py 2026-12-27T0355Z-intel S2`.
Watchlist tasking: sector-lens (public sector, Switzerland first)
Borderline re-checks (run the named test only, reopen only on the condition):
- CCC Request Tracker mail abuse (dropped 2026-12-26). Reopen if CCC or Best Practical names a flaw or a default that leaves the route open: one `news-search "Request Tracker CCC disclosure" --days 2` and the CCC page https://www.ccc.de/disclosure/2026-12-25-request-tracker-incident.
- amendes.gouv.fr fine-payment data compromise (dropped 2026-12-26). Reopen on a stated access route at the payment provider or on fine-scam messages reaching Swiss drivers: one `news-search "amendes.gouv.fr piratage prestataire" --days 2 --lang fr` and one for Swiss fine-scam messages.
