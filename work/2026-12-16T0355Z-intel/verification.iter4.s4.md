**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:48:37Z · ended_at=2026-12-16T05:52:17Z · duration_seconds=220

## Verification report: 2026-12-16T0355Z-intel (iter4.s4, role post-fix)

### Deltas

- 5 (FortiWeb Censys clause vs NCSC-CH): confirmed fixed; the Censys citation now ends after the clause Censys carries (Fortinet lists the flaw as not known to be exploited, none found as of December 15, 2026) and the NCSC-CH disagreement is uncited analysis.
- 6 (FortiWeb Censys-only claims, F12): confirmed fixed; the sourcing_note names the proof-of-concept report, the account-persistence advice and the scanning tool as Censys's own, and reads as provenance.
- 9 (FortiWeb section padding, F11): confirmed fixed; the 2026-12-16 section no longer repeats the fixed builds or the 7.4.13 point.
- verify_in_this_iteration: the FortiWeb sourcing_note reads as provenance (two sentences, Censys-only claims named); the DrayTek and TYPO3 notes belong to other shards.

### F14 Quantifier without source

#1 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · claim d98128b39e · "The bulletin lists a fixed build for every client it names, including 15.84.7 on desktop"
  the TeamViewer bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) names TeamViewer DEX, Frontline and Engage under '5. Products not affected' with no fixed build, and it states no affected range, so it never says every client has a fixed build; narrow to 'lists fixed builds per client and platform, including 15.84.7 on the desktop clients' (the Exposure line already words it that way)
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 0)

Coverage: no missed angle found
Claims: 40 in scope, 40 with a verdict row (F14 1, ok 39)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution
  claim_id: "d98128b39e"
  url_or_quote: "The bulletin lists a fixed build for every client it names, including 15.84.7 on desktop"
  summary: "the TeamViewer bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) names TeamViewer DEX, Frontline and Engage under '5. Products not affected' with no fixed build, and it states no affected range, so it never says every client has a fixed build; narrow to 'lists fixed builds per client and platform, including 15.84.7 on the desktop clients' (the Exposure line already words it that way)"
```

## Retro

The scope's passages for Fortinet PSIRT rows missed the Known Exploited field (it sits only in the raw HTML table, line 1620); a passage pointing at the raw page for table-only fields would save a grep.
The first Bash call that grepped the BACS raw HTML printed a 300 KB line; the grep helper should cap line width by default.
