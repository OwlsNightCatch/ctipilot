**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:23:26Z · ended_at=2026-12-24T05:27:58Z · duration_seconds=272

## Verification report: 2026-12-24T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- #2 Kansas sourcing_note: fixed (hit and targeted now stated as two populations, matching the AP's 'hit at least 17 states' and the governor release's 'over 30 other states').
- #6 Kansas summary and registry appositive: fixed (attached to Kansas in both).
- #17 Matrix42 password exception: fixed ('unless one was entered on a suspicious page' matches the university FAQ and article).
- #18 Matrix42 attack date and customer e-mail wording: fixed in summary, body and registry ('13 December attack', 'some of its e-mail with customers'); BornCity carries both.
- #19 ClickDimensions summary: fixed ('the listed connectors' credentials').
- #20 ClickDimensions on-premises route: fixed (action now changes the CRM On-Premises service-account password, carried by the 23 December post).
- #21 ClickDimensions 23 December post named at connector clauses: fixed (Exposure and takeaway).

### F2 Generic URLs

#1 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · "https://status.clickdimensions.com/"
  The vendor claims, including this fire's new Exposure, Defender takeaway and update-section citations, rest on the status page root, a slug-less dashboard (component list such as "US Data Center ... Major Outage" plus rolling incident posts). The incident permalink https://status.clickdimensions.com/incidents/ssjkfrq1f1h4, fetched in this pass (title "S1 - Service Incident - Service Temporarily Unavailable - Investigating"), carries the same 21 and 23 December posts and is the URL the eSentire advisory cites. Re-point sources[], the evidence source_url records and the inline citations to it, so the connector instructions do not vanish from the cited page once the incident ages off the root.
  class: revision

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 0)

Coverage: no missed angle found in the pages read for this shard (whole-run checks belong to s1)
Claims: 38 in scope, 38 with a verdict row (ok 38)

### Findings summary (machine-readable)

```yaml
- code: F2
  category: generic-url
  class: revision
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  url_or_quote: "https://status.clickdimensions.com/"
  summary: >-
    The vendor claims, including this fire's new Exposure, Defender takeaway and update-section citations, rest on the status page root, a slug-less dashboard (component list such as "US Data Center ... Major Outage" plus rolling incident posts). The incident permalink https://status.clickdimensions.com/incidents/ssjkfrq1f1h4, fetched in this pass (title "S1 - Service Incident - Service Temporarily Unavailable - Investigating"), carries the same 21 and 23 December posts and is the URL the eSentire advisory cites. Re-point sources[], the evidence source_url records and the inline citations to it, so the connector instructions do not vanish from the cited page once the incident ages off the root.
```

## Retro

The scope lists the CVE record only as a lookup behind the CERT-FR pointer, so the Evidian fix-build question cost a re-read of earlier findings; a note in the brief for declined or partial earlier findings on shard entries would save it.
