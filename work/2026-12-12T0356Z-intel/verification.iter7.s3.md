**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:56:47Z · ended_at=2026-12-12T06:04:14Z · duration_seconds=447

## Verification report: 2026-12-12T0356Z-intel (iter7.s3, role post-fix)

### Deltas

- iter6 #8 (F3, Booba update comparison cites): confirmed fixed. The sentence now cites Nau.ch for 'Ende Juni 2026', Proven Data for 'late June 2026' and The Record for 'end of July'; each clause is on its own page, and the Zynex 24 July / Dureco 1 December listings and USA focus are on Nau.ch.
- iter6 #9 (F5, Czech takeaway key rotation): confirmed fixed. The takeaway no longer mentions key rotation and now rests on the DIA/BleepingComputer facts (ID-card agendas unavailable on 2026-12-11).

### F3 Citation does not support the claim

#1 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim ad716b64d3 · "NemesIIS, the IIS flaw CVE-2026-142748, which Microsoft fixed the day it announced it and which Novinky reports as exploited in real attacks"
  (low confidence) The clause ends on the Novinky citation, which carries the CVE id, the 8 December announcement and fix, and NÚKIB's exploited-in-attacks statement, but no standalone 'IIS' or 'ASP.NET': it says only 'Bezpečnostní chyba nazvaná NemesIIS (CVE-2026-142748) se týká technologie Microsoftu, na které běží některé weby a online služby'. The IIS label comes from Deník N's name-based gloss (not cited in this clause), while Microsoft's 2026-12-11 post classes CVE-2026-142748 as 'a critical vulnerability affecting ASP.NET on Microsoft .NET Framework' and CISA KEV as 'Microsoft .NET Framework Code Injection Vulnerability'. Same label in the summary ('the exploited IIS flaw NemesIIS'). Fix: drop 'the IIS flaw' (say 'the Microsoft flaw NemesIIS, CVE-2026-142748') or attribute the IIS reading to Deník N.
  class: scope

### F11 Editorial / less-is-more flags

#2 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 2acc533ad5 · "were unavailable because the ministry's underlying services were ("
  The sentence ends on the dangling 'services were' before its citation (the DIA page says 'nedostupnosti podkladových služeb'); it reads as a truncated clause. Rewrite as '... because the ministry's underlying services were unavailable'.

### Verdict

CLEAN

Coverage: no missed angle found (shard s3 only; whole-run checks 19 and 20 belong to s1)
Claims: 51 in scope, 51 with a verdict row (F3 1, ok 50)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: ad716b64d3
  url_or_quote: "NemesIIS, the IIS flaw CVE-2026-142748, which Microsoft fixed the day it announced it and which Novinky reports as exploited in real attacks"
  summary: "(low confidence) The clause ends on the Novinky citation, which carries the CVE id, the 8 December announcement and fix, and NÚKIB's exploited-in-attacks statement, but no standalone 'IIS' or 'ASP.NET': it says only 'Bezpečnostní chyba nazvaná NemesIIS (CVE-2026-142748) se týká technologie Microsoftu, na které běží některé weby a online služby'. The IIS label comes from Deník N's name-based gloss (not cited in this clause), while Microsoft's 2026-12-11 post classes CVE-2026-142748 as 'a critical vulnerability affecting ASP.NET on Microsoft .NET Framework' and CISA KEV as 'Microsoft .NET Framework Code Injection Vulnerability'. Same label in the summary ('the exploited IIS flaw NemesIIS'). Fix: drop 'the IIS flaw' (say 'the Microsoft flaw NemesIIS, CVE-2026-142748') or attribute the IIS reading to Deník N."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 2acc533ad5
  url_or_quote: "were unavailable because the ministry's underlying services were ("
  summary: "The sentence ends on the dangling 'services were' before its citation (the DIA page says 'nedostupnosti podkladových služeb'); it reads as a truncated clause. Rewrite as '... because the ministry's underlying services were unavailable'."
```

## Retro

The scope file is 560 lines in two Reads; one-call-per-page greps worked, but passages for derived labelled lines were often the wrong page, so I grepped by claim vocabulary instead.
Cached bodies are keyed by hash, not URL, and `cached <url>` prints two relative paths; absolute paths would save a failed sed round.
None beyond that.
