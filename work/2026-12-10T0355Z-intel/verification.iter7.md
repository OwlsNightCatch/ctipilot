**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T06:17:22Z · ended_at=2026-12-10T06:20:15Z · duration_seconds=173

## Verification report: 2026-12-10T0355Z-intel (iter7, role fix-check)

### Deltas

- 1. TeamViewer title 'fixed in 15.84.7 on desktop': confirmed fixed; bulletin Desktop Clients table gives 15.84.7, mobile and legacy carry other builds.
- 2. TeamViewer headline '(15.84.7 on desktop)': confirmed fixed; no new defect.
- 3. Dragos Exposure (internet-reachable Rockwell controller; MicroLogix 1100/1400 and CompactLogix named as hit): confirmed against the Dragos page re-read; no new defect.
- 4. Dragos / Hacker News 'about 1,800 MicroLogix controllers' sentence: confirmed (THN: 'targeted about 1,800 MicroLogix controllers'), cited, next to Dragos 'nearly 2,000'; contradiction now surfaced.
- 5. Run record Primarschule Wilen line: confirmed; coverage_backlog.md has no Wilen row (grep 0), the open-row fact line says 2 (wastewater, AIM), and the slice/digest files carry the Booba Project 2026-12-09 leak-site claim with no press and no school-site notice.
- 6. Exchange Update section and record summary: confirmed; fresh MSRC read last revised 2026-12-06, Revisions lists only rev 1, still says 'specifying CVE-2026-42897'; blog Updated Dec 08 Version 9.0 and gives -CVE CVE-2026-145693; KEV added 2026-12-07 (cisa-kev recipe).
- 7. NemesIIS Huntress clause: confirmed; breakdown bound to 'over 1,579 servers' at 2026-12-09 21:00 UTC (Update #2), 2,261 hosts at 2026-12-10 02:30 UTC (Update #3).
- 8. GreyNoise record summary: confirmed; the CVE-2026-98432 relay-host sentence matches the post (self-check script on the hop box, nftables drop of IPv4 packets with IP options); 'without saying which succeeded' holds.
- 9. HashiCorp Exposure 'may be exposed if the assessment HashiCorp has not finished finds further ...': confirmed against HCSEC-2026-64 ('remains ongoing').
- 10. Synology 2026-12-10 record summary: facts confirmed against the advisory revision table; one advisory F11 on the narration wording (finding on claim dbb27630f6); the immutable 2026-11-29 record left as decided.

### F11 Editorial / less-is-more flags

#1 · 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write · claim dbb27630f6 · "so the 2026-11-29 section now says every affected branch except DSM 6.2 had a fixed release that day"
  the 2026-12-10 record summary narrates the in-place edit of an earlier section ('the 2026-11-29 section now says') rather than stating the fact; the 2026-11-29 section itself says 'now has a fixed release' with no 'that day' date. A neutral wording would be: 'Synology's advisory listed no fixed release for DSM 6.2 until revision 5 of 2026-12-09, which gives 6.2.4-25556-9.' Advisory only; the facts it states hold against the advisory's revision table (rev 4 2026-11-26 BeeStation OS 1.5, rev 5 2026-12-09 DSM 6.2).

### Verdict

CLEAN

Coverage: no missed angle found (fix-check: whole-run checks 19 and 20 not run)
Claims: 24 in scope, 24 with a verdict row (ok 24)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write
  claim_id: dbb27630f6
  url_or_quote: "so the 2026-11-29 section now says every affected branch except DSM 6.2 had a fixed release that day"
  summary: "the 2026-12-10 record summary narrates the in-place edit of an earlier section ('the 2026-11-29 section now says') rather than stating the fact; the 2026-11-29 section itself says 'now has a fixed release' with no 'that day' date. A neutral wording would be: 'Synology's advisory listed no fixed release for DSM 6.2 until revision 5 of 2026-12-09, which gives 6.2.4-25556-9.' Advisory only; the facts it states hold against the advisory's revision table (rev 4 2026-11-26 BeeStation OS 1.5, rev 5 2026-12-09 DSM 6.2)."
```

## Retro

Pointers were enough: one grep per page, plus one fresh MSRC read and the cisa-kev recipe, settled all 24 claims.
none
