**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:33:34Z · ended_at=2026-12-18T05:37:32Z · duration_seconds=238

## Verification report: 2026-12-18T0355Z-intel (iter4.s6, role post-fix)

### Deltas

- 14 (FortiWeb sourcing_note, PoC report ownership): confirmed fixed. The note now says Censys and Lava each report a public proof of concept (Censys: 'Public proof-of-concept code has appeared on GitHub since December 10, 2026, including a tool for scanning and exploitation at scale'; Lava: 'A public proof of concep[t] appeared around December 13') and that the scanning-tool report is Censys's own; Lava names no scanning tool.
- 15 (FortiWeb Detection tail): confirmed fixed. The clause now reads 'so read the management-API request log and SSH login events', which follows from Lava's SSH login, backup request and server-pool PUT calls.
- 19 (SonicWall Defender takeaway, fixed build): confirmed fixed. The sentence cites psirt.global and the psirtapi record; the psirtapi 'Fixed Product' table gives 12.4.3-04052 (platform-hotfix) and higher, which the psirt.global page lacks (04052 appears 0 times in its extract, url and jina copies).

### F11 Editorial / less-is-more flags

#1 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 8932f10bf4 · "Lava Security saw exploitation on its own honeypot from 2026-12-15, including a configuration theft and sign-ins to internal applications within two hours."
  The summary's 'within two hours' has no anchor. Lava dates it from the intruder's login on 16 December ('A day later, an intruder logged in with a backdoor account ... and less than two hours later it had stolen the device's configuration'), a day after the first exploitation on 15 December, so a reader can take it as two hours from the start of exploitation. The record summary's 'within about two hours' has the same gap. Name the anchor ('within two hours of logging in on 2026-12-16') in the summary and the record summary.
  class: count

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: count
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: "8932f10bf4"
  url_or_quote: "Lava Security saw exploitation on its own honeypot from 2026-12-15, including a configuration theft and sign-ins to internal applications within two hours."
  summary: "The summary's 'within two hours' has no anchor. Lava dates it from the intruder's login on 16 December ('A day later, an intruder logged in with a backdoor account ... and less than two hours later it had stolen the device's configuration'), a day after the first exploitation on 15 December, so a reader can take it as two hours from the start of exploitation. The record summary's 'within about two hours' has the same gap. Name the anchor ('within two hours of logging in on 2026-12-16') in the summary and the record summary."
```

## Retro

Both pages of each entry were short, so reading the cached bodies whole once was cheaper than per-claim greps.
The scope passage for claim 99f4eed607 (an absence claim about a second observer) pointed at an NCSC-CH page that cannot settle it; a web search for corroboration did. Pointing absence-of-corroboration claims at a search step would save a look.
none
