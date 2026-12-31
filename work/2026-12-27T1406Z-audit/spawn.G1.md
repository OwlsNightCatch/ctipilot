# G1: vulnerabilities and exploitation (audit coverage re-sweep)

- Run id `2026-12-27T1406Z-audit`. Today is 2026-12-27, the audit started at 2026-12-27T14:06:12Z. `window_hours` 168 (2026-12-20T14:06Z to 2026-12-27T14:06Z), `developing_window_hours` 168.
- Domain: re-research the window's vulnerabilities and exploitation **as if for the first time**: KEV additions, national-CERT advisories, vendor PSIRTs, exploitation reports, public exploits. Return everything that would clear PD-11, with discovery traces. The main agent compares your return with the store, so return a covered item only when an in-window fact is missing from its entry.
- Slice: `work/2026-12-27T1406Z-audit/slice.S1.md`. It ends with the CVE rows and the 10 revised cited pages: return an `update-of` item for each revision that changes what a reader does, and name for every other one why it changes nothing.
- Dedup: `work/2026-12-27T1406Z-audit/prior_coverage_brief.research.md`, then `python3 tools/coverage_lookup.py check 2026-12-27T1406Z-audit <CVE…> "<name>" <url>` for each candidate, `entity "<name>"` for names. Never the full `prior_coverage.json` or the registry.
- Ledgers: `work/2026-12-27T1406Z-audit/url-liveness.tsv` for WebFetch reads, `tools/claim.py` before you drill an item. Close with `python3 tools/findings_close.py 2026-12-27T1406Z-audit G1`.
- Watchlist tasking: products (the list is empty).
- Scheduled multi-product releases in the window and every CVE in them that is exploited, publicly disclosed, or reachable without a login at CVSS 9.0 or more: an item, or one line on why it fails.
- Unswept stretch: 2026-12-27T03:55Z to 14:06Z. An item whose primary is dated there comes back as an item only when it clears the critical or high bar, else as one `coverage_gaps` line with URL and date.
- Drops of the week's fires worth a second look, each with its reopen condition (check whether the fact exists now, one or two calls each):
  - LiteLLM December GHSAs: a KEV listing, a public exploit or exploitation reports.
  - ConnectWise R1Soft CVE-2026-155756: exploitation, public PoC or scanning.
  - Xen Orchestra CVE-2026-91974/91975/91976 and XWiki CVE-2026-152679: exploitation or a weaponised PoC.
  - Node.js CVE-2026-143945: a tested PoC or exploitation.
  - Trend Micro Apex One, Ubiquiti, Axios, Nextcloud 2FA, OpenWrt uhttpd releases of 2026-12-22/23: exploitation, and whether any single flaw gives an unauthenticated network attacker control. That drop was made as a group, so read each advisory.
  - LemonLDAP::NG's 16 flaws: a default-configuration takeover path. It is an identity provider.
  - Webmin CVE-2026-158983 and CVE-2026-159154: a fix or exploitation.
  - Apinizer CVE-2026-160189 to CVE-2026-160191: exploitation.
- The CVE stream carried no leads in this window (`work/2026-12-27T1406Z-audit/stream-review.md`), so nothing beside the feeds has looked for exploited CVEs: look at the EUVD and CISA rows of the slice with that in mind.
