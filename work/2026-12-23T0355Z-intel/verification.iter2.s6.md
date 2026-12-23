**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:55:48Z · ended_at=2026-12-23T04:59:43Z · duration_seconds=235

## Verification report: 2026-12-23T0355Z-intel (iter2.s6, role post-fix)

### Deltas

- 27 ServiceNow sourcing note: confirmed fixed (KEV record shows dateAdded 2026-12-22).
- 28 ServiceNow fixed field: confirmed fixed (KB3241765 table carries the Zurich, Australia and Brazil families); one low-confidence note on the CNA's Zurich Patch 10 bound.
- 58 Evidian 'could let': confirmed fixed on title, headline, summary and body.
- 59 Evidian status enisa-critical: confirmed fixed.
- 60 Evidian SaaS in exposure and takeaway: confirmed fixed.
- 61 CAREL single-source: confirmed fixed (CAREL identified, CSIRT Italia coordinated, CERT-FR restates).
- 62 CAREL version check: confirmed fixed, cited to CAREL's verification steps.
- 63 CAREL preserve/export: partial. Action, takeaway, Detection and record summary fixed; the Update section still gives factory-reset without preserve or export (F8). Action wording garbled (F11).
- 66 Evidian vendor page removed: not sound. The login claim now cites EUVD, which does not carry it (F3), and the entry is left with no vendor primary (F6, F12).
- 67 Evidian detection line: confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 0428610eb8 · "The record points to Evidian's advisory q009697, which requires a customer login ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033))"
  The cited EUVD record (re-read fresh) carries only the bare reference 'https://customercare.evidian.com/page/q009697' and says nothing about a login. The login wall is on the vendor page, which the delta-66 decision removed from sources. The summary ('the vendor advisory is login-only'), the sourcing_note and cves[].fixed ('vendor advisory needs a login') rest on the same uncited page. Cite the vendor page for this clause and list it in sources.

#5 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim e05039168f · "**Exposure:** ... that offers WebAuthn/FIDO2 and whose API an attacker can reach ([ENISA EUVD])"
  (low confidence) The EUVD record states no 'offers WebAuthn/FIDO2' precondition, only missing authentication in the WebAuthn/FIDO2 REST API of both deployment types. The clause reads as an inference that could let a tenant without FIDO2 sign-in dismiss exposure although nothing cited says the API is absent there. Drop 'that offers WebAuthn/FIDO2' or mark it as an inference.
  class: scope

### F6 Strengthen primary source

#2 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · "sources: only https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033 (role primary)"
  The only source is ENISA's copy of a CVE record on another party's product ('Assigner: OCD'; the CVE record names CNA OCD), with no vendor advisory or discloser cited. The vendor PSIRT page is https://customercare.evidian.com/page/q009697: a fresh fetch serves the public title 'Q009697 - WAM: WebAuthn credential management API accessible without authentication.' behind a login-only body. Restore it as the primary source (title as the vendor's confirmation, login stated).

### F8 Needs more research

#4 · 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable · claim 642f3d7af1 · "## Update section: 'on signs of compromise to factory-reset the supervisor, change all passwords and update'"
  Delta 63 was applied to the action, takeaway, Detection and record summary but not to the section, which still gives the short procedure. CAREL orders 'preserve the evidence, restrict network access ... and contact psirt@carel.com', then export the plant configuration and diagnostic log and take a full backup before the factory reset; a reader of the section wipes evidence and set points. The record summary ('preserve evidence and take exports before a factory reset') also states more than the section does. Add the preserve and export steps to the section.
  class: actions

#6 · 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated · claim 307605e0a4 · "fixed: 'the fixed build for each Zurich, Australia and Brazil patch family in ServiceNow's table in KB3241765'"
  (low confidence) The CNA record the entry already cites for Yokohama also lists '<Zurich Patch 10 Hot Fix 4b', a Zurich bound for a family KB3241765's table (Patch 12 upward) does not list, so a Patch 10 operator finds no fixed build here. Its bounds are ambiguous (it also lists '<Zurich Patch 12'); if kept, name Patch 10 Hot Fix 4b beside the Yokohama build as the CNA record's bound.
  class: fix

### F11 Editorial / less-is-more flags

#7 · 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable · claim 919f8871ab · "actions[0]: 'preserving its logs for unexpected privileged logins without delaying the update and reviewing them again after it'"
  Garbled after the fix: logs cannot be 'preserved for unexpected logins', and 'again' refers to a first review the sentence never orders, although CAREL says 'Before updating, review and preserve the device logs'. Write 'reviewing and preserving its logs for unexpected privileged logins before the update, without delaying it, and again after it'.
  class: actions

### F12 Single-source item without its flag

#3 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 143ac1a8c9 · "verification: single-source-national-cert"
  The national-CERT carve-out covers ENISA only where it is the primary disclosing party or owns the advisory. This record is assigned by OCD ('Assigner: OCD') on Evidian's product and ENISA mirrors it. Set verification: single-source (the sourcing_note already names the third-party numbering authority).
  class: attribution

### Verdict

NEEDS_FIXES (truth: 1, editorial: 3, advisory: 3)

Coverage: no missed angle found (shard s6; whole-run checks belong to s1)
Claims: 33 in scope, 33 with a verdict row (F12 1, F3 2, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: "0428610eb8"
  url_or_quote: "The record points to Evidian's advisory q009697, which requires a customer login ([ENISA EUVD, 2026-12-22](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033))"
  summary: "The cited EUVD record (re-read fresh) carries only the bare reference 'https://customercare.evidian.com/page/q009697' and says nothing about a login. The login wall is on the vendor page, which the delta-66 decision removed from sources. The summary ('the vendor advisory is login-only'), the sourcing_note and cves[].fixed ('vendor advisory needs a login') rest on the same uncited page. Cite the vendor page for this clause and list it in sources."
- code: F6
  category: strengthen-primary-source
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  url_or_quote: "sources: only https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033 (role primary)"
  summary: "The only source is ENISA's copy of a CVE record on another party's product ('Assigner: OCD'; the CVE record names CNA OCD), with no vendor advisory or discloser cited. The vendor PSIRT page is https://customercare.evidian.com/page/q009697: a fresh fetch serves the public title 'Q009697 - WAM: WebAuthn credential management API accessible without authentication.' behind a login-only body. Restore it as the primary source (title as the vendor's confirmation, login stated)."
- code: F12
  category: single-source-flag-missing
  class: attribution
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: "143ac1a8c9"
  url_or_quote: "verification: single-source-national-cert"
  summary: "The national-CERT carve-out covers ENISA only where it is the primary disclosing party or owns the advisory. This record is assigned by OCD ('Assigner: OCD') on Evidian's product and ENISA mirrors it. Set verification: single-source (the sourcing_note already names the third-party numbering authority)."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable
  claim_id: "642f3d7af1"
  url_or_quote: "## Update section: 'on signs of compromise to factory-reset the supervisor, change all passwords and update'"
  summary: "Delta 63 was applied to the action, takeaway, Detection and record summary but not to the section, which still gives the short procedure. CAREL orders 'preserve the evidence, restrict network access ... and contact psirt@carel.com', then export the plant configuration and diagnostic log and take a full backup before the factory reset; a reader of the section wipes evidence and set points. The record summary ('preserve evidence and take exports before a factory reset') also states more than the section does. Add the preserve and export steps to the section."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: "e05039168f"
  url_or_quote: "**Exposure:** ... that offers WebAuthn/FIDO2 and whose API an attacker can reach ([ENISA EUVD])"
  summary: "(low confidence) The EUVD record states no 'offers WebAuthn/FIDO2' precondition, only missing authentication in the WebAuthn/FIDO2 REST API of both deployment types. The clause reads as an inference that could let a tenant without FIDO2 sign-in dismiss exposure although nothing cited says the API is absent there. Drop 'that offers WebAuthn/FIDO2' or mark it as an inference."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated
  claim_id: "307605e0a4"
  url_or_quote: "fixed: 'the fixed build for each Zurich, Australia and Brazil patch family in ServiceNow's table in KB3241765'"
  summary: "(low confidence) The CNA record the entry already cites for Yokohama also lists '<Zurich Patch 10 Hot Fix 4b', a Zurich bound for a family KB3241765's table (Patch 12 upward) does not list, so a Patch 10 operator finds no fixed build here. Its bounds are ambiguous (it also lists '<Zurich Patch 12'); if kept, name Patch 10 Hot Fix 4b beside the Yokohama build as the CNA record's bound."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable
  claim_id: "919f8871ab"
  url_or_quote: "actions[0]: 'preserving its logs for unexpected privileged logins without delaying the update and reviewing them again after it'"
  summary: "Garbled after the fix: logs cannot be 'preserved for unexpected logins', and 'again' refers to a first review the sentence never orders, although CAREL says 'Before updating, review and preserve the device logs'. Write 'reviewing and preserving its logs for unexpected privileged logins before the update, without delaying it, and again after it'."
```

## Retro

The CAREL PDF's .extract.txt is 428 KB of raw PDF bytes, so the scope's passages from it were binary; the decoded .pdf.txt sidecar should be the pages: body.
Removing a source during remediation should re-run the adjacency check on every clause and frontmatter line that relied on it.
