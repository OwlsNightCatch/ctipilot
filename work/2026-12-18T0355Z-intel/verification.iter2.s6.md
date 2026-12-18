**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:08:26Z · ended_at=2026-12-18T05:14:37Z · duration_seconds=371

## Verification report: 2026-12-18T0355Z-intel (iter2.s6, role post-fix)

### Deltas

- 24 (NemesIIS 26M count and country shares): confirmed fixed. The 2026-12-18 section and the record summary carry no 26 million figure or country share (grep on the entry finds none); the remaining 91 web shells on 48 servers matches ESET.
- 26 (FileMaker 'record, updated 2026-12-17'): applied in summary and sourcing_note, correct against the EUVD page; the body clause now reads 'in its 2026-12-17 update, marks it exploited', which binds the marker to the update (low confidence F3, claim 66c23cbd7c).
- 27 (FileMaker modality): confirmed fixed. Exposure keeps CISA's 'could bypass' hedge, matching the KEV shortDescription.
- 46 (Drupal sourcing_note and verification): confirmed fixed. The note names CISA's KEV listing of 2026-12-17 (KEV dateAdded 2026-12-17 verified) and verification is multi-source; cves status and tags carry cisa-kev.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim b2f54f362c · "says scans for vulnerable IIS servers began on 2026-12-04, four days before Microsoft's disclosure"
  ESET (https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/) says 'scans for vulnerable IIS servers worldwide began as early as December 4th, or four days before Microsoft disclosed the flaw'. The clause drops 'as early as' and states a start date where ESET gives the earliest date it saw. A defender sets a lookback from this date. Write 'began as early as 2026-12-04'.
  class: modality

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 2467b962df · "ESET reports mass exploitation attempts, scanning from four days before disclosure and three China-aligned groups"
  Record summary drops two bounds the ESET page carries and the section keeps in part: 'scans ... began as early as December 4th' and 'at least three China-aligned advanced persistent threat (APT) groups'. Write 'scanning from as early as four days before disclosure and at least three China-aligned groups'.
  class: count

#3 · 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine · claim 66c23cbd7c · "scores it CVSS 3.1 9.1 and, in its 2026-12-17 update, marks it exploited since 2026-11-23"
  (low confidence) The EUVD page prints 'updated Dec 17, 2026, 4:56:28 AM' and, separately, 'Exploited since Nov 23, 2026'; it does not say the 17 December update added the exploited marker (the CVE record's CISA-ADP SSVC entry is dated 2026-12-16). The clause binds the marker to that update. The summary and sourcing_note use the safer 'ENISA's record, updated 2026-12-17, marks it'; give the body the same wording.
  class: revision

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 1)

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (F3 3, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "b2f54f362c"
  url_or_quote: "says scans for vulnerable IIS servers began on 2026-12-04, four days before Microsoft's disclosure"
  summary: "ESET (https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/) says 'scans for vulnerable IIS servers worldwide began as early as December 4th, or four days before Microsoft disclosed the flaw'. The clause drops 'as early as' and states a start date where ESET gives the earliest date it saw. A defender sets a lookback from this date. Write 'began as early as 2026-12-04'."
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "2467b962df"
  url_or_quote: "ESET reports mass exploitation attempts, scanning from four days before disclosure and three China-aligned groups"
  summary: "Record summary drops two bounds the ESET page carries and the section keeps in part: 'scans ... began as early as December 4th' and 'at least three China-aligned advanced persistent threat (APT) groups'. Write 'scanning from as early as four days before disclosure and at least three China-aligned groups'."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine
  claim_id: "66c23cbd7c"
  url_or_quote: "scores it CVSS 3.1 9.1 and, in its 2026-12-17 update, marks it exploited since 2026-11-23"
  summary: "(low confidence) The EUVD page prints 'updated Dec 17, 2026, 4:56:28 AM' and, separately, 'Exploited since Nov 23, 2026'; it does not say the 17 December update added the exploited marker (the CVE record's CISA-ADP SSVC entry is dated 2026-12-16). The clause binds the marker to that update. The summary and sourcing_note use the safer 'ENISA's record, updated 2026-12-17, marks it'; give the body the same wording."
```

## Retro

Siemens SSA-135195 extract flattens the per-CVE mitigation list; the raw html.txt (mitigations-section, line ~5423) was needed to see which CVE each bullet belongs to.
Cache and scope were complete; one grep per page was enough except ESET and Siemens. A pre-grep of mitigation list structure in the scope passages would save a call.
