**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:44:46Z · ended_at=2026-12-20T17:59:00Z · duration_seconds=854

## Verification report: 2026-12-20T1406Z-audit (iter3.s8, role post-fix)

### Deltas

- #10 rapid7 sourcing_note: confirmed fixed (two sentences of provenance, no workflow language).
- #28 vmsa actions[0]: confirmed fixed (scoped to vCenters below 9.1.2, 9.0.2.0300 or 8.0 U3m).
- #29 vmsa VCF 5.x and Telco fixes: confirmed fixed (KB344935 and KB467817 match Broadcom 39937).
- #34 nemesiis 'As read on 2026-12-16' wording: confirmed removed.
- #36 nemesiis Siemens SSA-774070 V1.2: confirmed fixed (V1.2 of 2026-12-14; SiPass and Siveillance Video all versions).
- #37 nemesiis main-analysis count: confirmed fixed (3,722 as of 2026-12-15 19:21 UTC; see finding on the 'nearly a third' proportion, a new low-confidence item).
- #38 nemesiis Detection copy-then-delete: confirmed fixed and matches ASEC.
- #41 nemesiis 2026-12-16 section: confirmed unchanged from base.
- #47 nemesiis legacy path handling attribution: confirmed fixed (watchTowr for the requirement, Huntress for default web.config and pre-4.6.2).
- #56 danfoss summary 'up to and including 5.4.0': confirmed fixed (Midnight Blue 'All up to and including 5.4.0').
- #57 danfoss 'through a refrigeration supplier': confirmed restored.
- #60 danfoss 'as of 2026-12-20 lists': confirmed in section and record summary.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 295b16886e · "As of 2026-12-15 19:21 UTC Huntress counts at least 3,722 impacted servers, and on nearly a third attackers went beyond the initial exploit"
  (low confidence) Huntress gives the 3,722 count as of December 15 19:21 UTC (Update #9) but prints 'On nearly a third of impacted servers, attackers went beyond the initial exploit' only in Update #7 (as of December 11, 3,374 servers); the sentence binds the older proportion to the newer count and date. Scope the proportion to 2026-12-11 or drop it.
  class: date

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 60c57ef622 · "which lets the request reach an old administration page in the Windows component store ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/))"
  (low confidence) ASEC names only the file C:\Windows\WinSxS\x86_netfx4-aspnet_webadmin_<version>\default.aspx and says it is installed by default; the words 'old' and 'administration page' are not on the ASEC page (ReversingLabs' post, cited elsewhere in the entry, carries 'an old ASP.NET administration page in the Windows component store (WinSxS)'). Either cite ReversingLabs for that clause or write 'a default.aspx under the WinSxS aspnet_webadmin folder'.
  class: scope

#3 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 4d37018a74 · "needed for three further flaws; the advisory's ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) may let an attacker with network access execute code on the host."
  (low confidence) After naming VMSA-2026-0012, 'the advisory's' reads as VMSA-2026-0012, but CVE-2026-123910 and CVE-2026-123911 belong to VMSA-2026-0011 (Broadcom 39626: 'A malicious actor with network access to ESX may execute code on the host'); 39937's CVE list is CVE-2026-149556 to CVE-2026-149568. Write 'VMSA-2026-0011's ESX I/O filter flaws'.
  class: scope

### F8 Needs more research

#7 · 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine · claim 6ef5c9f57d · "neither source offers a stable first date of exploitation"
  (low confidence) ENISA's GHSA alias record for EUVD-2026-85431 lists the CSIRT Italia bulletin BL01/261123 (2026-11-23) among its references; the ACN copy (https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate) lists CVE-2026-86934 with the POC and EXPLOITATION columns '-' (listed, not flagged). The match with ENISA's earlier 'exploited since Nov 23' bears on the no-stable-date conclusion; weak evidence, read it before acting.
  class: date

### F11 Editorial / less-is-more flags

#4 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 33a0ed3e16 · "Broadcom's README for this advisory now points vCenter customers to VMSA-2026-0012"
  'now' carries no date; the README prints 'VMSA-2026-0012 was released on December 17, 2026, with updates for vCenter' and the changelog update of 2026-12-17. Name 2026-12-17 in place of 'now'.
  class: date

#5 · 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix · claim a5c1f8b3b9 · "techniques: [T1204.002, T1204.004, T1105, T1218.011]"
  Rapid7's own ATT&CK table lists T1036.002 and T1036.007 (right-to-left override and double-extension masquerading), which the body describes as the 236 filename-spoofing tests; the list omits them. Advisory only.
  class: attribution

#6 · 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine · claim 1f805ce76d · "ENISA's record dates the exploitation from 2026-12-16 instead of the 2026-11-23 it gave two days earlier"
  The record summary names the superseded date 2026-11-23, while the 2026-12-20 section says only that ENISA 'no longer carries its earlier exploited-since date'. Name the superseded date in the section (a past-tense correction is allowed) or trim the summary to what the section states.
  class: revision

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1); one low-confidence F8 on the Claris first-exploitation date
Claims: 59 in scope, 59 with a verdict row (F3 3, ok 56)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 295b16886e
  url_or_quote: As of 2026-12-15 19:21 UTC Huntress counts at least 3,722 impacted servers, and on nearly a third attackers went beyond the initial exploit
  summary: '(low confidence) Huntress gives the 3,722 count as of December 15 19:21 UTC (Update #9) but prints ''On nearly a third of impacted servers, attackers went beyond the initial exploit'' only in Update #7 (as of December 11, 3,374 servers); the sentence binds the older proportion to the newer count and date. Scope the proportion to 2026-12-11 or drop it.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 60c57ef622
  url_or_quote: which lets the request reach an old administration page in the Windows component store ([AhnLab ASEC, 2026-12-16](https://asec.ahnlab.com/en/97175/))
  summary: (low confidence) ASEC names only the file C:\Windows\WinSxS\x86_netfx4-aspnet_webadmin_<version>\default.aspx and says it is installed by default; the words 'old' and 'administration page' are not on the ASEC page (ReversingLabs' post, cited elsewhere in the entry, carries 'an old ASP.NET administration page in the Windows component store (WinSxS)'). Either cite ReversingLabs for that clause or write 'a default.aspx under the WinSxS aspnet_webadmin folder'.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: 4d37018a74
  url_or_quote: needed for three further flaws; the advisory's ESX I/O filter flaws CVE-2026-123910 and CVE-2026-123911 (9.8 each) may let an attacker with network access execute code on the host.
  summary: '(low confidence) After naming VMSA-2026-0012, ''the advisory''s'' reads as VMSA-2026-0012, but CVE-2026-123910 and CVE-2026-123911 belong to VMSA-2026-0011 (Broadcom 39626: ''A malicious actor with network access to ESX may execute code on the host''); 39937''s CVE list is CVE-2026-149556 to CVE-2026-149568. Write ''VMSA-2026-0011''s ESX I/O filter flaws''.'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: 33a0ed3e16
  url_or_quote: Broadcom's README for this advisory now points vCenter customers to VMSA-2026-0012
  summary: '''now'' carries no date; the README prints ''VMSA-2026-0012 was released on December 17, 2026, with updates for vCenter'' and the changelog update of 2026-12-17. Name 2026-12-17 in place of ''now''.'
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix
  claim_id: a5c1f8b3b9
  url_or_quote: 'techniques: [T1204.002, T1204.004, T1105, T1218.011]'
  summary: Rapid7's own ATT&CK table lists T1036.002 and T1036.007 (right-to-left override and double-extension masquerading), which the body describes as the 236 filename-spoofing tests; the list omits them. Advisory only.
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine
  claim_id: 1f805ce76d
  url_or_quote: ENISA's record dates the exploitation from 2026-12-16 instead of the 2026-11-23 it gave two days earlier
  summary: The record summary names the superseded date 2026-11-23, while the 2026-12-20 section says only that ENISA 'no longer carries its earlier exploited-since date'. Name the superseded date in the section (a past-tense correction is allowed) or trim the summary to what the section states.
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine
  claim_id: 6ef5c9f57d
  url_or_quote: neither source offers a stable first date of exploitation
  summary: (low confidence) ENISA's GHSA alias record for EUVD-2026-85431 lists the CSIRT Italia bulletin BL01/261123 (2026-11-23) among its references; the ACN copy (https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate) lists CVE-2026-86934 with the POC and EXPLOITATION columns '-' (listed, not flagged). The match with ENISA's earlier 'exploited since Nov 23' bears on the no-stable-date conclusion; weak evidence, read it before acting.
```

## Retro

Scope rows for cited clauses carry no urls on every row (the key is absent on frontmatter and uncited rows), so the clause-to-page mapping needed the entry text again.
Pre-located passages on cves[] and summary rows pointed at co-cited pages, not the owning advisory; grepping the page by distinctive tokens was faster.
None otherwise.
