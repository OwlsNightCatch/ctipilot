# G3: threat research and APT (audit coverage re-sweep)

- Run id `2026-12-27T1406Z-audit`. Today is 2026-12-27, the audit started at 2026-12-27T14:06:12Z. `window_hours` 168 (2026-12-20T14:06Z to 2026-12-27T14:06Z), `developing_window_hours` 168.
- Domain: re-research the window's threat research **as if for the first time**: sweep the research-blog listing of each publisher across the window dates, which is the discovery path that does not run through CVE or KEV channels. Read the listing page, not only the feed: a feed that carries the newest posts alone hides older ones (Okta's feed did so last week). Return everything that would clear PD-11 with discovery traces. The main agent compares your return with the store, so return a covered item only when an in-window fact is missing from its entry.
- Slice: `work/2026-12-27T1406Z-audit/slice.S3.md`, with the active-threat watch at its end. For the 82 quiet records the probe read the feeds: spot-check the listings of the large labs among them (Unit 42, Talos, Mandiant/GTIG, Microsoft, ESET, Kaspersky, Check Point, SentinelOne, Proofpoint, Trend Micro, Sekoia, Volexity, Okta, Elastic, Huntress, Red Canary).
- Dedup: `work/2026-12-27T1406Z-audit/prior_coverage_brief.research.md`, then `python3 tools/coverage_lookup.py check 2026-12-27T1406Z-audit …` for each candidate, `entity "<name>"` for names. Never the full `prior_coverage.json` or the registry.
- Ledgers: `work/2026-12-27T1406Z-audit/url-liveness.tsv` for WebFetch reads, `tools/claim.py` before you drill an item. Close with `python3 tools/findings_close.py 2026-12-27T1406Z-audit G3`.
- Watchlist tasking: none.
- For each item you recover, give the publication date and the publisher's source id, because the main agent checks which fire last swept that source.
- Unswept stretch: 2026-12-27T03:55Z to 14:06Z. An item whose primary is dated there comes back as an item only when it clears the critical or high bar, else as one `coverage_gaps` line with URL and date.
- Drops of the week's fires worth a second look, each with its reopen condition:
  - Group-IB Linux sshd PAM hook intrusion: a named victim sector or a second report.
  - Unit 42 ClickFix dual loaders: a detection step the store lacks.
  - DarkSword/Coruna loader on lavazza.ch: a second lab or a public-body site carrying the loader.
  - Lazarus BLINDINGCAN rewrite (Gen Digital): a European or public-sector victim. Also say whether Gen Digital's research listing is worth a source record.
  - Lupovis FortiGate SSL-VPN operator files: a second source or a Swiss victim.
  - The Cabal (KELA profile, Nestlé, USPS): a named vector.
