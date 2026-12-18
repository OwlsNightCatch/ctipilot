**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T04:50:44Z · ended_at=2026-12-18T04:55:54Z · duration_seconds=310

## Verification report: 2026-12-18T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 24e2ffcff9 · "and the CVE record identifies 10.1.21 as fixed, but Rapid7 lists 10.1.16 through 10.1.23 as affected (cited to https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)"
  The cited tracker page says "The published CVE record, updated on December 10, lists 10.1.16 through 10.1.21 as affected", and the CVE Program record (cveawg.mitre.org/api/cve/CVE-2026-93643, dateUpdated 2026-12-10) gives version 10.1.16 lessThanOrEqual 10.1.21, status affected, defaultStatus unaffected: 10.1.21 is the top of the affected range, not a fixed release. Rewrite the clause to say the CVE record, updated 2026-12-10, lists 10.1.16 through 10.1.21 as affected. The same wording is in sourcing_note ("the CVE record names 10.1.21 as fixed") and in the cves[CVE-2026-93643].fixed field.
  class: fix

#2 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim b9e7bb9c38 · "fixed: "No complete confirmed fix as of 2026-12-17 (Rapid7); the CVE record names 10.1.21 and Zimbra's release notes list an unnumbered OnlyOffice fix""
  (low confidence) In a fixed field, "the CVE record names 10.1.21" reads as the record naming 10.1.21 as the fix; the CVE record (dateUpdated 2026-12-10) names 10.1.21 only as the upper bound of the affected range (10.1.16 lessThanOrEqual 10.1.21, status affected), and the cited tracker page says it "lists 10.1.16 through 10.1.21 as affected". The literal words are true but mislead; say the record lists 10.1.16 through 10.1.21 as affected, or drop that clause.
  class: fix

### F8 Needs more research

#3 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "## Update - 2026-12-18T04:37:55Z (four local escalations CVE-2026-50057, CVE-2026-50056, CVE-2026-93645, CVE-2026-93640)"
  The update adds four root-escalation CVEs with public PoCs and gives no detection for them, though Rapid7's part 4 states one: "Preserve sudo logs, including /var/log/auth.log and its rotations on Ubuntu, together with available process and file evidence", names a host investigation guide and log-hunting tool in the tracker, and warns "The PoCs can remove payload files and restore configuration, so investigators should also check historical logs for activity no longer evident on disk." The entry's Detection line covers only the OnlyOffice flaws; add the sudo-log (auth.log) telemetry class and the historical-log caveat for the four local flaws, cited to the Rapid7 post.

### F11 Editorial / less-is-more flags

#4 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "ESET Research reports more than 26 million blocked exploitation attempts in the week from 2026-12-09, 22% of them against systems in the United States and 7% in Germany"
  Vendor-telemetry volume and country shares (and the same 26 million in the record summary) do not change a defender decision and ESET itself notes "Many of the 26 million attempts that we blocked over the week were directed at the same systems repeatedly"; the delta that matters is the scanning from 2026-12-04 and the three named APT groups. Consider dropping the count and percentages.

#5 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · "tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available] with cves[].status [exploited, patch-available, cisa-kev]"
  The record adds cisa-kev to the CVE status but the tags list does not carry cisa-kev, while the NemesIIS entry's tags do and 191 of 222 stored entries with a cisa-kev status carry the tag. Low severity: add the tag (declaring it in the record's fields) or leave as is.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 3)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 33 in scope, 33 with a verdict row (F3 2, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 24e2ffcff9
  url_or_quote: and the CVE record identifies 10.1.21 as fixed, but Rapid7 lists 10.1.16 through 10.1.23 as affected (cited to https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93643.md)
  summary: 'The cited tracker page says "The published CVE record, updated on December 10, lists 10.1.16 through 10.1.21 as affected", and the CVE Program record (cveawg.mitre.org/api/cve/CVE-2026-93643,
    dateUpdated 2026-12-10) gives version 10.1.16 lessThanOrEqual 10.1.21, status affected, defaultStatus unaffected: 10.1.21 is the top of the affected range, not a fixed release. Rewrite the clause to
    say the CVE record, updated 2026-12-10, lists 10.1.16 through 10.1.21 as affected. The same wording is in sourcing_note ("the CVE record names 10.1.21 as fixed") and in the cves[CVE-2026-93643].fixed
    field.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: b9e7bb9c38
  url_or_quote: 'fixed: "No complete confirmed fix as of 2026-12-17 (Rapid7); the CVE record names 10.1.21 and Zimbra''s release notes list an unnumbered OnlyOffice fix"'
  summary: (low confidence) In a fixed field, "the CVE record names 10.1.21" reads as the record naming 10.1.21 as the fix; the CVE record (dateUpdated 2026-12-10) names 10.1.21 only as the upper bound
    of the affected range (10.1.16 lessThanOrEqual 10.1.21, status affected), and the cited tracker page says it "lists 10.1.16 through 10.1.21 as affected". The literal words are true but mislead; say
    the record lists 10.1.16 through 10.1.21 as affected, or drop that clause.
- code: F8
  category: needs-more-research
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: '## Update - 2026-12-18T04:37:55Z (four local escalations CVE-2026-50057, CVE-2026-50056, CVE-2026-93645, CVE-2026-93640)'
  summary: 'The update adds four root-escalation CVEs with public PoCs and gives no detection for them, though Rapid7''s part 4 states one: "Preserve sudo logs, including /var/log/auth.log and its rotations
    on Ubuntu, together with available process and file evidence", names a host investigation guide and log-hunting tool in the tracker, and warns "The PoCs can remove payload files and restore configuration,
    so investigators should also check historical logs for activity no longer evident on disk." The entry''s Detection line covers only the OnlyOffice flaws; add the sudo-log (auth.log) telemetry class
    and the historical-log caveat for the four local flaws, cited to the Rapid7 post.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: ESET Research reports more than 26 million blocked exploitation attempts in the week from 2026-12-09, 22% of them against systems in the United States and 7% in Germany
  summary: Vendor-telemetry volume and country shares (and the same 26 million in the record summary) do not change a defender decision and ESET itself notes "Many of the 26 million attempts that we blocked
    over the week were directed at the same systems repeatedly"; the delta that matters is the scanning from 2026-12-04 and the three named APT groups. Consider dropping the count and percentages.
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  url_or_quote: 'tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available] with cves[].status [exploited, patch-available, cisa-kev]'
  summary: 'The record adds cisa-kev to the CVE status but the tags list does not carry cisa-kev, while the NemesIIS entry''s tags do and 191 of 222 stored entries with a cisa-kev status carry the tag.
    Low severity: add the tag (declaring it in the record''s fields) or leave as is.'
```

## Retro

The scope's passages on the Zimbra claims were the tracker index rather than the per-CVE page, so the CVE-record-versus-fixed question needed the raw CVE JSON; a cves[] row for a vendor-CNA record could print the record's affected range inline.
A claim whose citation clause sits mid-sentence (the Zimbra body claim) shows only the tail, so the earlier half of the same sentence (the CVE-record clause) had to be found from the review file.
