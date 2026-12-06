**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T16:31:03Z · ended_at=2026-12-06T16:43:03Z · duration_seconds=720

## Verification report: 2026-12-06T1406Z-audit (iter3.s2, role post-fix)

### Deltas

- 8 N-able Intune/Remote Control phrase: confirmed fixed (N-able page: "we temporarily disabled the N-central Intune integration and direct Remote Control"; section and record summary now say so)
- 9 N-able actions[0] bundling (pre-existing F18): declined and carried in the report watch items; text unchanged this fire, no new defect
- 12 Java4Shell 2026-11-19 update: confirmed fixed for the section (Keycloak option attributed to Tenable update of 2026-11-18, which the page labels "Update November 18 ... mitigation guidance from Keycloak"; distribution clause removed). Residual advisory F11: the 2026-11-19 record summary still carries the removed clause
- 13 Mitel sourcing_note "when first read": confirmed fixed (qualifier restored). Residual low-confidence advisory F11: "still at revision 2.0" lacks an as-of date
- 15 CyberAv3ngers title, summary and Defender takeaway: confirmed fixed (Unit 42: "This does not imply that the legitimate product is flawed"; Siemens quote hedged: "potential misconfigurations or insecure operations", "have not identified increased attack levels or unknown vulnerabilities"; record fields now body, title, summary)
- 16 Mitel record summary: confirmed fixed (states the 2026-12-02 file descriptions by type, the action pointer and the sourcing-note change)
- 1-4 report counts and 14 nginx belong to shard s1 or another shard: not checked here

### F11 Editorial / less-is-more flags

#1 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · "updates[] record 2026-11-19T05:03:07Z summary: "Tenable says Red Hat and Ubuntu had released no fix and Debian only an unstable-branch fix as of 2026-11-18, with Keycloak recommending a JVM option as the interim mitigation.""
  This fire removed the Red Hat, Ubuntu and Debian clause from the "## Update — 2026-11-19T05:03:07Z" section because Tenable's revised FAQ no longer carries it (fresh/cached page has no Red Hat/Ubuntu/Debian unfixed statement; line 158 now reads "As of November 19, Red Hat has released fixed OpenJDK packages"), but the 2026-11-19 record summary still states it. The record summary and its section now disagree; trim the clause from that record summary (the 2026-12-06T14:52:20Z record already explains the removal). Advisory only.
  class: revision

#2 · 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection · "sourcing_note: "Mitel's advisory, still at revision 2.0, makes no exploitation statement""
  (low confidence) A status that can change should read "as of <date>" (canonical phrasing). The sourcing_note says "still at revision 2.0" with no date; the 2026-12-02 section dates the same status, and a read on 2026-12-06 still shows revision 2.0, so the claim is true today. Add "as of 2026-12-06" or drop "still". Advisory only.
  class: date

### Verdict

CLEAN

Coverage: no missed angle found (shard s2 reads only; whole-run checks 19 and 20 belong to s1)
Claims: 64 in scope, 64 with a verdict row (ok 64)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: 'updates[] record 2026-11-19T05:03:07Z summary: "Tenable says Red Hat and Ubuntu had released no fix and Debian only an unstable-branch fix as of 2026-11-18, with Keycloak recommending a JVM option as the interim mitigation."'
  summary: This fire removed the Red Hat, Ubuntu and Debian clause from the "## Update — 2026-11-19T05:03:07Z" section because Tenable's revised FAQ no longer carries it (fresh/cached page has no Red Hat/Ubuntu/Debian unfixed statement; line 158 now reads "As of November 19, Red Hat has released fixed OpenJDK packages"), but the 2026-11-19 record summary still states it. The record summary and its section now disagree; trim the clause from that record summary (the 2026-12-06T14:52:20Z record already explains the removal). Advisory only.
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  url_or_quote: 'sourcing_note: "Mitel''s advisory, still at revision 2.0, makes no exploitation statement"'
  summary: (low confidence) A status that can change should read "as of <date>" (canonical phrasing). The sourcing_note says "still at revision 2.0" with no date; the 2026-12-02 section dates the same status, and a read on 2026-12-06 still shows revision 2.0, so the claim is true today. Add "as of 2026-12-06" or drop "still". Advisory only.
```

## Retro

The F5 cves[] and uncited record-summary claims carry no pre-located passage, so each needed a hand lookup on the BSI WID and THN pages; a passage for per-CVE affected-branch claims would save several calls.
The cached Cisco node-js body prints the v1.16 revision-table date as 2026-NOV-03 against the header "Last Updated 2026 December 3": a page-side typo worth a note in the scope file when a claim cites the header date.
none beyond the above
