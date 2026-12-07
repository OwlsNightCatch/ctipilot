# Brief: S3 — run 2026-12-07T0356Z-intel

1. Run id: 2026-12-07T0356Z-intel. Today is 2026-12-07, current time 2026-12-07T03:56Z (UTC). window_hours = 26, developing_window_hours = 72 (gap to previous intel fire 24 h; intraday-to-standard window, zero new items is a healthy outcome).
2. Domain: S3 Research & reporting. Slice: work/2026-12-07T0356Z-intel/slice.S3.md.
3. Dedup: work/2026-12-07T0356Z-intel/prior_coverage_brief.research.md; for any candidate run `python3 tools/coverage_lookup.py check 2026-12-07T0356Z-intel …`; entities through `coverage_lookup.py entity`. A match is an update-of candidate with its delta, never a new item.
4. Ledgers: work/2026-12-07T0356Z-intel/url-liveness.tsv (WebFetch reads), work/2026-12-07T0356Z-intel/claimed.tsv (`tools/claim.py`). Body cache through `fetch_source.py --run 2026-12-07T0356Z-intel`. Close with `python3 tools/findings_close.py 2026-12-07T0356Z-intel S3`.
5. Watchlist tasking: none
6. Domain extras for this fire:
   - No outage backfill (gap 24 h).
   - Re-check (borderline-drop, reopen conditions): MIOU malicious Python MCP servers (reopen on a public-sector or European victim, or an MCP client vendor shipping a launch-time control); Alibaba aliyun CLI prompt injection (reopen on a confirmed leak or a Swiss deployment); Cato ReLeak Copilot chains (reopen on exploitation or a customer-side control); Linux Netfilter conntrack CVE-2026-139281 (reopen on a PoC, exploitation, KEV listing, or a Debian/Ubuntu fix with exploitation signal).
   - Flag ANNUAL REPORT items per PD-9.
