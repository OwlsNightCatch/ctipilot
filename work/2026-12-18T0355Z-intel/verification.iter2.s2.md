**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:08:27Z · ended_at=2026-12-18T05:15:07Z · duration_seconds=400

## Verification report: 2026-12-18T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #21 Zimbra CVE record range: confirmed fixed. Tracker CVE-2026-93643.md says 'The published CVE record, updated on December 10, lists 10.1.16 through 10.1.21 as affected'; cve-record gives CNA rapid7, updated 2026-12-10, 10.1.16 <= 10.1.21 affected. Body, sourcing_note and fixed field now say affected, not fixed.
- #22 Zimbra fixed-field wording: confirmed fixed. The fixed field no longer reads as the record naming 10.1.21 as the fix.
- #23 Zimbra detection for the four root CVEs: confirmed fixed. Update section carries sudo-log preservation and the historical-log check, both verbatim-supported by Rapid7 part 4 (IoCs section).
- #28 SIG sourcing_note: confirmed fixed. Only 20 Minutes says 'Selon un communique diffuse ce jeudi'; the raw bluewin lede has 'a precise jeudi l'entreprise' (dropped by the extract), so 'one SIG statement of 2026-12-17' holds.
- #29 SIG registry note: confirmed fixed, wording now 'SIG statement relayed by Keystone-ATS; 20 Minutes calls it a communique', supported by the bluewin raw lede.
- #30 Bedag Abraxas: confirmed fixed. Inside IT 2026-12-15 carries no Abraxas mention; the sentence now reads 'cantonal IT offices operate eFJ2' ('Zustaendig dafuer sind die jeweiligen Informatikaemter und kantonalen Dienstleister', plus the page's Korrigendum 18.50 on operation).
- #31 SIG 'transfer ground': confirmed fixed, now 'The follow-on risk is impersonation', which bluewin supports.

### F3 Citation does not support the claim

#1 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim fd632ef22f · "cves[CVE-2026-93645].affected: "ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23""
  The per-CVE tracker page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md) separates the two: "confirmed_vulnerable | ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23 Network Edition on Ubuntu 22.04" and "affected_versions | ZCS 10.1.0 through 10.1.23; exact introduced release unknown"; the tracker index row (cited) also reads "10.1.0–10.1.23". The field gives the tested set as the affected set, so a defender on 10.1.17 to 10.1.20 reads it as untested or unaffected. State the affected range as 10.1.0 through 10.1.23 (introduced release unknown) and keep the four tested builds as the confirmation set. The other three CVEs' fields match their pages.
  class: version

#3 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 1f92882d1f · "summary: "Rapid7's post of 2026-12-17 adds four local escalations from zimbra to root" (same wording in the update record summary)"
  (low confidence) Rapid7's part 4 Overview says the Postfix, mailbox-startup and statistics-log findings "each provide arbitrary root command execution. The fourth flaw uses Zimbra's DNS-cache wrapper to read protected files and create or append to files as root. It does not directly provide a root shell". CVE-2026-93640 is root file read and append, not an escalation to root execution. The update section words it correctly ("root file access through the DNS-cache wrapper"); the summary and record summary flatten it. Say "three escalations to root command execution and a fourth that reads and writes root-owned files".
  class: scope

### F8 Needs more research

#2 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "cves[CVE-2026-93640].fixed: "Incomplete fix in 10.1.23 (Rapid7)" and the update section's "Rapid7 marks ... the fourth 'Incomplete fix in 10.1.23'""
  Zimbra's own ZCS 10.1.23 release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23, release date Dec 17, 2026, read fresh) list under Security Fixes: "Fixed a local privilege escalation vulnerability by restricting sudo permissions for the zmunbound utility." The entry gives only Rapid7's verdict that this fix is incomplete, so a reader does not learn that the vendor claims the zmunbound flaw fixed in 10.1.23 and Rapid7 disputes it. Cite the 10.1.23 release notes for the vendor's statement and set the Rapid7 finding against it.
  class: fix

### F11 Editorial / less-is-more flags

#4 · 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports · "updates[2026-12-18T04:43:10Z].summary: "Ti&m, the supplier that won the 2025 eFJ2 operation, maintenance and support tender, says it does not operate eFJ2 ...""
  The record summary leaves out the section's lead fact, that Ti&m announced on 2026-12-13 its own AI-based cyberattack, which it says it contained (it only alludes to "its own attack"). The record should state what the section states, no more, no less. Advisory only.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 2)

Coverage: no missed angle found (shard s2 scope; whole-run checks belong to s1)
Claims: 35 in scope, 35 with a verdict row (F3 2, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: "fd632ef22f"
  url_or_quote: "cves[CVE-2026-93645].affected: \"ZCS as tested by Rapid7 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23\""
  summary: "The per-CVE tracker page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md) separates the two: \"confirmed_vulnerable | ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23 Network Edition on Ubuntu 22.04\" and \"affected_versions | ZCS 10.1.0 through 10.1.23; exact introduced release unknown\"; the tracker index row (cited) also reads \"10.1.0–10.1.23\". The field gives the tested set as the affected set, so a defender on 10.1.17 to 10.1.20 reads it as untested or unaffected. State the affected range as 10.1.0 through 10.1.23 (introduced release unknown) and keep the four tested builds as the confirmation set. The other three CVEs' fields match their pages."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: "cves[CVE-2026-93640].fixed: \"Incomplete fix in 10.1.23 (Rapid7)\" and the update section's \"Rapid7 marks ... the fourth 'Incomplete fix in 10.1.23'\""
  summary: "Zimbra's own ZCS 10.1.23 release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23, release date Dec 17, 2026, read fresh) list under Security Fixes: \"Fixed a local privilege escalation vulnerability by restricting sudo permissions for the zmunbound utility.\" The entry gives only Rapid7's verdict that this fix is incomplete, so a reader does not learn that the vendor claims the zmunbound flaw fixed in 10.1.23 and Rapid7 disputes it. Cite the 10.1.23 release notes for the vendor's statement and set the Rapid7 finding against it."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: "1f92882d1f"
  url_or_quote: "summary: \"Rapid7's post of 2026-12-17 adds four local escalations from zimbra to root\" (same wording in the update record summary)"
  summary: "(low confidence) Rapid7's part 4 Overview says the Postfix, mailbox-startup and statistics-log findings \"each provide arbitrary root command execution. The fourth flaw uses Zimbra's DNS-cache wrapper to read protected files and create or append to files as root. It does not directly provide a root shell\". CVE-2026-93640 is root file read and append, not an escalation to root execution. The update section words it correctly (\"root file access through the DNS-cache wrapper\"); the summary and record summary flatten it. Say \"three escalations to root command execution and a fourth that reads and writes root-owned files\"."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports
  url_or_quote: "updates[2026-12-18T04:43:10Z].summary: \"Ti&m, the supplier that won the 2025 eFJ2 operation, maintenance and support tender, says it does not operate eFJ2 ...\""
  summary: "The record summary leaves out the section's lead fact, that Ti&m announced on 2026-12-13 its own AI-based cyberattack, which it says it contained (it only alludes to \"its own attack\"). The record should state what the section states, no more, no less. Advisory only."
```

## Retro

The extract of a bluewin page dropped the raw lede that carries the attribution ('a precise jeudi l'entreprise'); a scope note flagging 'extract starts mid-article' would have saved the raw-HTML read.
Per-CVE tracker pages were not cached for four cves[] rows; listing them under pages: would save fetches.
