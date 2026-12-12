**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T06:05:55Z · ended_at=2026-12-12T06:11:35Z · duration_seconds=340

## Verification report: 2026-12-12T0356Z-intel (iter8.s3, role post-fix)

### Deltas

- 3 (Magnolia entities): confirmed fixed; entities carry product:magnolia-cms and product:magnolia-dx-core, coverage_lookup shows the ENTRY line on the DX Core key.
- 7 (Czech flaw label): confirmed fixed; Detection reads 'NemesIIS, CVE-2026-142748' and the summary 'the exploited Microsoft flaw NemesIIS', no IIS or ASP.NET label remains; Novinky carries the CVE id, the 8 December announcement and fix, and NÚKIB's exploited-in-real-attacks statement.
- 8 (Czech DIA clause): confirmed fixed; 'because the ministry's underlying services were unavailable' matches DIA 'z důvodu nedostupnosti podkladových služeb Ministerstva vnitra'.

### F4 Unsupported / hallucinated facts

#1 · 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · "sectors: [technology, public-sector]"
  (low confidence) None of the five cached pages the entry cites (Magnolia 6.4.11 and 6.4.12 release notes, both known-issues pages, EUVD-2026-153848) names a public-sector Magnolia user, a victim sector or any targeting; the body itself says 'Whether any site of the constituency runs an unpatched build is not known.' The public-sector tag therefore rests on nothing cited. Either cite the page that ties Magnolia to the public sector or set sectors to [technology].
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (the Greek Ministry of Digital Governance item BleepingComputer mentions has a borderline-drop line in the run record)
Claims: 43 in scope, 43 with a verdict row (ok 43)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template
  url_or_quote: "sectors: [technology, public-sector]"
  summary: "(low confidence) None of the five cached pages the entry cites (Magnolia 6.4.11 and 6.4.12 release notes, both known-issues pages, EUVD-2026-153848) names a public-sector Magnolia user, a victim sector or any targeting; the body itself says 'Whether any site of the constituency runs an unpatched build is not known.' The public-sector tag therefore rests on nothing cited. Either cite the page that ties Magnolia to the public sector or set sectors to [technology]."
```

## Retro

The scope held 43 claims over 15 pages, so one grep per page plus reading the cached extract bodies directly was enough; the pre-located passages were truncated and the Fortinet Recovery section needed a ranged Read of the body.
A run-record grep for settled advisories (date label, Magnolia priority) would save re-deriving earlier iteration decisions; the remediation files answer it but are not linked from the scope rows.
