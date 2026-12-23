**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:02:28Z · ended_at=2026-12-23T05:06:06Z · duration_seconds=218

## Verification report: 2026-12-23T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- 13 (Czech record summary states Babis's reason): confirmed fixed against the CTK article
- 14 (he and Kintr): confirmed fixed
- 15 (do not recognise): confirmed fixed, matches the README
- 16 (restriction stays until a fixed release is installed): confirmed fixed in actions[0]
- 24 (Evidian vendor page restored and cited for the login wall): confirmed, the page shows its title and a login notice
- 25 (vendor page primary, date basis stated): confirmed
- 26 (verification single-source): confirmed
- 28 (WebAuthn/FIDO2 precondition removed): confirmed, the body no longer states it
- 29 (declined, Zurich Patch 10 bound): KB3241765's table starts at Zurich Patch 12 and the CNA bounds also list below Zurich Patch 12, so no new defect

### F4 Unsupported / hallucinated facts

#1 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 4f2f96052b · "Evidian's own advisory shows only its title publicly, prints no date (the date is the record's) and keeps the fix behind a customer login."
  (low confidence) No cited page says the advisory holds a fix. The cached copies of https://customercare.evidian.com/page/q009697 show the title and 'This page is only available to logged-in users.' with no fix, version or remediation wording, and the EUVD and CNA records name no fixed version or solution (their upper affected bounds only imply one). Narrow to 'keeps its content behind a customer login'.
  class: fix

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 39 in scope, 39 with a verdict row (F4 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: "4f2f96052b"
  url_or_quote: "Evidian's own advisory shows only its title publicly, prints no date (the date is the record's) and keeps the fix behind a customer login."
  summary: "(low confidence) No cited page says the advisory holds a fix. The cached copies of https://customercare.evidian.com/page/q009697 show the title and 'This page is only available to logged-in users.' with no fix, version or remediation wording, and the EUVD and CNA records name no fixed version or solution (their upper affected bounds only imply one). Narrow to 'keeps its content behind a customer login'."
```

## Retro

Cost most: the scope file lists every passage and mention inline (45 kB) and was mostly read for claim ids and texts.
A scope row for a github commit page could name the raw-page date field, since the extract marks its date as inferred and the check needs the html copy.
