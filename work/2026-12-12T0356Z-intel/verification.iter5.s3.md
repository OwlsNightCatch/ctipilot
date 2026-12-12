**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:36:35Z · ended_at=2026-12-12T05:42:56Z · duration_seconds=381

## Verification report: 2026-12-12T0356Z-intel (iter5.s3, role post-fix)

### Deltas

- 7 (Magnolia KEV clause): confirmed fixed. The clause cites the CISA KEV feed (catalogVersion 2026.12.11, dateReleased 2026-12-11T20:18Z); fetch_source cisa-kev prints 'CVE-2026-141170 not in KEV'; the feed is in sources[].
- 8 (Secret Blizzard takeaway, access path): confirmed fixed. Google's section 'Deployment via Malicious RDP Files' says 'GTIG observed STOCKSTAY being deployed following successful phishing attempts using malicious RDP configuration files'; Microsoft's guidance lists restricting outbound RDP to external or public networks; both carried correctly and scoped to STOCKSTAY.
- 10 (Secret Blizzard summary hedge): confirmed fixed. The summary now binds the moderate-confidence hedge to the Storm-2453 sub-cluster assessment, matching Microsoft's sentence.
- 13 (Booba record summary): confirmed fixed. The summary now states the end-of-June 2026 first-activity date and the two earlier Swiss company listings, matching the second section paragraph and nau.ch.
- 14 (Booba sourcing_note, Frag link): confirmed fixed. The note says the sources differ on how firmly the group is tied to Frag and that Proven Data rates it a low-confidence hypothesis; The Record says the group appears to be a rebrand.

### F14 Quantifier without source

#1 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim 0f4ffdd950 · "Microsoft Threat Intelligence is the only publisher of the ShadowWraith and Storm-2453 analysis"
  (low confidence) Neither cited page says that no other publisher covers ShadowWraith or Storm-2453: Microsoft's page only reads 'ShadowWraith is used by Storm-2453, who Microsoft assesses with moderate confidence is a sub-cluster of Secret Blizzard', and Google's report predates and does not mention either name. A standard web search for 'ShadowWraith Storm-2453' surfaced no second publisher, which does not establish absence. The same unbounded 'only' was bounded to 'only source reviewed' on the Magnolia entry in an earlier pass; write 'the only source reviewed for the ShadowWraith and Storm-2453 analysis'.
  class: scope

### F18 Action-item discipline

#2 · 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · claim 52d50b60cd · "Update every Magnolia 6.2, 6.3 and 6.4 instance that runs the Form or Public User Registration module to 6.2.78-sp1, 6.3.28-sp1, 6.4.11-sp1 or, on 6.4.12, 6.4.12-sp2"
  (low confidence) The module qualifier ('that runs the Form or Public User Registration module') is stated by the 6.4.11 known-issues page for the mail-rendering CVE, but the 6.4.12-sp2 target rests on a different page: the 6.4.12 known-issues page reads 'Magnolia 6.4.12 and earlier versions have security vulnerabilities, which Magnolia 6.4.12-sp2 fixes. Apply the service pack as soon as possible.' It names no CVE and no module limit. As written, the action tells a 6.4.12 owner without those modules to skip a service pack the vendor advises unconditionally. Split it: the module-limited update to the three -sp1 builds for this CVE, and 6.4.12-sp2 on 6.4.12 without the module condition.
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (shard s3; whole-run checks 19 and 20 belong to s1)
Claims: 51 in scope, 51 with a verdict row (F14 1, F18 1, ok 49)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
  claim_id: 0f4ffdd950
  url_or_quote: "Microsoft Threat Intelligence is the only publisher of the ShadowWraith and Storm-2453 analysis"
  summary: "(low confidence) Neither cited page says that no other publisher covers ShadowWraith or Storm-2453: Microsoft's page only reads 'ShadowWraith is used by Storm-2453, who Microsoft assesses with moderate confidence is a sub-cluster of Secret Blizzard', and Google's report predates and does not mention either name. A standard web search for 'ShadowWraith Storm-2453' surfaced no second publisher, which does not establish absence. The same unbounded 'only' was bounded to 'only source reviewed' on the Magnolia entry in an earlier pass; write 'the only source reviewed for the ShadowWraith and Storm-2453 analysis'."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template
  claim_id: 52d50b60cd
  url_or_quote: "Update every Magnolia 6.2, 6.3 and 6.4 instance that runs the Form or Public User Registration module to 6.2.78-sp1, 6.3.28-sp1, 6.4.11-sp1 or, on 6.4.12, 6.4.12-sp2"
  summary: "(low confidence) The module qualifier ('that runs the Form or Public User Registration module') is stated by the 6.4.11 known-issues page for the mail-rendering CVE, but the 6.4.12-sp2 target rests on a different page: the 6.4.12 known-issues page reads 'Magnolia 6.4.12 and earlier versions have security vulnerabilities, which Magnolia 6.4.12-sp2 fixes. Apply the service pack as soon as possible.' It names no CVE and no module limit. As written, the action tells a 6.4.12 owner without those modules to skip a service pack the vendor advises unconditionally. Split it: the module-limited update to the three -sp1 builds for this CVE, and 6.4.12-sp2 on 6.4.12 without the module condition."
```

## Retro

The page-by-page walk worked: one grep per page covered all claims; Microsoft and Google pages needed two extra reads for absence claims (victim, access vector) that carried no mentions block.
The ledger rows for derived Detection sentences carry no passage, so each needed a manual read of the Microsoft page; a mentions block for derived telemetry sentences would save a call.
