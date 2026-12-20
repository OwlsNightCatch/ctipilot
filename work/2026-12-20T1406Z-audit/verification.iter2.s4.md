**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:14:33Z · ended_at=2026-12-20T17:24:12Z · duration_seconds=579

## Verification report: 2026-12-20T1406Z-audit (iter2.s4, role post-fix)

### Deltas

- 24 php: confirmed fixed. The Register citation now ends the CVE-2026-115560 clause and the page names that CVE ('One of the vulnerabilities is another remote code execution (RCE) flaw, tracked as CVE-2026-115560'); no two-flaw count rests on it (the GHSA pair carries the session flaws).
- 25 php: confirmed fixed. sourcing_note no longer names watchTowr; the watchTowr FAQ URL returns HTTP 404 on a fresh fetch, and the CNA scores it cites check out via cve-record (9.2 and 8.8).
- 35 vmsa: confirmed fixed. Section names VMSA-2026-0012.1 of 2026-12-18 for 9.0.2.0400; the advisory change log reads '2026-12-18 VMSA-2026-0012.1 Updated advisory to add vCenter 9.0.2.0400 (fixed version) in the Response Matrix.'
- 36 vmsa: confirmed fixed. Summary, body and Defender takeaway use the VMSA-2026-0012 vCenter builds; no leftover 'needs no further vCenter update'. One new problem introduced: actions[0] now sends vCenters already on 9.1.2 or 8.0 U3m to update 'because CISA lists CVE-2026-123903 as exploited' (finding F18).
- 37 vmsa: confirmed fixed. Section adds Workstation/Fusion 26H2 and Remote Console 13.1.2 matching the response matrix. VCF 5.x and Telco vCenter rows of the same matrix are still missing (finding F8).
- 40 jfrog: confirmed fixed. JFrog is cited on the CVE-2026-66384 sentence and 'KEV-listed' is gone; the remaining '(patched 12 August)' rests on a page that prints only Date Published 12 Aug 2026 (low-confidence F3).
- 41 jfrog: confirmed fixed. 'the advisory lists the fixed builds' carries no per-build date.
- 42 jfrog: confirmed fixed. Wiz page prints 'September 17, 2026 7PM UTC: Added section on malicious Groovy plugins observed in post-exploitation activity and additional IOCs'; the survives-patching and private.key statements sit in that section.
- 43 jfrog: confirmed fixed (same as 42, section clause names the 2026-09-17 addition).
- 44 jfrog: confirmed fixed. Record summary states the section's facts (workaround, Wiz plugin persistence, may-allow wording), no field names; the JFrog advisory page itself carries the 'may allow' sentence.
- 47 vmsa: confirmed fixed. Record summary states the vCenter builds carrying both advisories' fixes.
- 63 greynoise: confirmed fixed. Record summary and section state visibility ended around 2026-11-02 and seven sectors listed as examples; the post lists financial services, energy, government, transportation, mining, engineering and manufacturing.
- 71 f5: declined in iteration 1, not re-raised.
- 92 barracuda: confirmed fixed. Detection no longer names scheduled tasks; the page has no mention of them.
- 93 barracuda: confirmed fixed. Section and record summary state the advisory no longer mentions an automatic-patching setting or scheduled tasks; the page carries neither.
- 94 barracuda: declined in iteration 1, not re-raised.

### F3 Citation does not support the claim

#4 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim d693300444 · "the Medium-severity Docker-cache path-traversal bug on the same product already covered separately (patched 12 August) ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories))"
  (low confidence) The cited JFrog page gives CVE-2026-66384 only as 'Medium | ... | <7.146.35; 7.161.0 -> 7.161.16 | 12 Aug 2026 | 12 Aug 2026' (Date Published / Date Updated) and its fix table (7.146.35, 7.161.16); it prints no patch-release date. The stored entry for that CVE calls 12 August the date of 'JFrog's own advisory, published 2026-08-12'. Say 'advisory published 12 August' instead of 'patched 12 August'.
  class: date

#5 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · claim 384dcf7136 · "Barracuda says patch BNSF-40690 has been deployed automatically to ESG appliances, asks customers to confirm that it has been applied and to apply it manually as soon as possible where it has not ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754))"
  (low confidence) The body clause (and the Exposure and Detection clauses beside it) states the advisory's current wording under the publication label 2026-12-16 without naming the revision or the read day, while the new 2026-12-20 section says Barracuda 'now says' it and that the page was updated on 2026-12-18 (the page prints only 'Indicators of compromise (IOCs) have been added'). A reader of the body alone takes the 12-16 advisory to have said 'deployed automatically to ESG appliances'; the prior state of this entry cited the same URL for 'appliances that have automatic patching enabled'. Name 'as updated on 2026-12-18' (or the read day 2026-12-20) in the clause.
  class: revision

#6 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · claim 226fc93819 · "The EUVD record dates exploitation from 2024-12-05, two years before the CVE was published, and no other cited source gives a start date ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540))"
  (low confidence) This is a statement about the current state of a living database record, now with neither the revision nor a read day in the prose (the internal improvement dropped 'as updated on 2026-12-10'). The page prints 'Published Dec 9, 2026, 3:39:21 PM, updated Dec 16, 2026, 1:11:55 AM ... Exploited since Dec 5, 2024'. Canonical form for a record revised in place is 'as read on 2026-12-20' or 'updated 2026-12-16'; the same applies to the present-tense 'reads' in the 2026-12-13 section (claim 482971bac6).
  class: revision

#7 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "As read on 2026-12-16, Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, 2026-12-18](https://techdocs.broadcom.com/.../vcenter-9-0-2-0300-release-notes.html))"
  (low confidence) Changed this fire: the citation labels moved from 2026-12-14 to 2026-12-18 (9.0.2.0300 notes) and 2026-12-17 (9.1.2 notes), which are the pages' JSON-LD datePublished values, while the clause still says the notes were read on 2026-12-16, two days before the label. A page published 2026-12-18 cannot have been read on 2026-12-16, so either the metadata date is a re-render date (the pages' own text dates the builds '24 NOV 2026') or the read date is wrong. Reconcile the sentence with the label, for example by dropping 'As read on 2026-12-16' or naming the read day of the copy actually cited.
  class: date

### F8 Needs more research

#2 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "cves[CVE-2026-149565/-149566/-149567].affected: "vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds"; fixed: "vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012)""
  VMSA-2026-0012's vCenter response matrix (Broadcom 39937) has two more fixed-version rows the entry drops, although its VMSA-2026-0011 rows carry the equivalent VCF line ('VCF 5.2.5 (KB88287)'): 'VMware Cloud Foundation | vCenter | 5.x | ... | Async patch to 8.0 U3n | Async Patching Guide: KB344935', and Telco Cloud Platform / Telco Cloud Infrastructure vCenter rows fixed per KB467817. A VCF 5.x or Telco operator cannot tell from the cves rows, the 2026-12-20 section or actions[0] how to get the fix. Add the VCF 5.x async patch to 8.0 U3n (KB344935) and the Telco KB467817 to the cves fixed fields and the section.
  class: fix

#3 · 2026-12-17/cve-2026-151754-barracuda-email-security-gateway · "**Detection:** telemetry classes are the mail log records ... and the file state on the appliance; Barracuda says it is contacting customers ..."
  The only change Barracuda's revision declares is 'Updated December 18, 2026, at 5:00 pm EST: Indicators of compromise (IOCs) have been added', with 'To support threat hunting, we are sharing the following indicators of compromise' and a table that classes six hosts as attacker nodes (CN, HK) and 'Operational relay - admin-UI access' / 'recon/port scan'. The new section says IOCs were added, yet Detection, the actions and the defender takeaway still name only mail-log and file-state telemetry; none tells the reader to check ESG web-interface access and perimeter logs against the advisory's indicator table (no IP needs to be repeated). That is the telemetry class the revision supports and the one that survives log removal by the attacker. Add one Detection clause pointing to the advisory's IOC table for web-interface and perimeter logs.
  class: revision

### F11 Editorial / less-is-more flags

#8 · 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws · "The release fixes two session flaws: CVE-2026-115560, the RCE identifier reserved in October and left open by that release"
  'that release' has no antecedent now that the sentence no longer names the October release (the replaced text read 'the item the October release left open'); the only release in the sentence is 'The release' that fixes the flaw, so the clause can be read as the 8.5.13 release leaving it open. Write 'left open by the October emergency release'.

### F18 Action-item discipline

#1 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 9f5a4b9da9 · "Update every vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n now, ... including vCenters already on 9.1.2 or 8.0 U3m, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 as exploited and Broadcom lists no workaround."
  The 'because CISA lists CVE-2026-123903 as exploited' rationale does not hold for the population this fire added, vCenters already on 9.1.2 or 8.0 U3m: those builds already carry the CVE-2026-123903 fix (Hive Pro: 'Upgrade to vCenter 8.0 U3m, 9.0.2.0300 or 9.1.2'), and the reason they still need the VMSA-2026-0012 build is CVE-2026-149565, -149566 and -149567, which the advisory rates 'Important' (8.8, 7.2, 7.2) and no cited source reports exploited (brcm.tech QnA: 'Systems running vCenter 9.1.2 or 8.0 U3m from VMSA-2026-0011 still need the update in this advisory'). The action therefore sends already-fixed vCenters into an update 'now' on a reason that is about a different flaw. Split it: unpatched vCenters now (exploited), and vCenters on 9.1.2 or 8.0 U3m to the 0012 build on the regular cycle for the three Important flaws, or state the real reason.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 3, advisory: 5)

Coverage: not assessed in shard s4 (whole-run checks 19 and 20 belong to shard s1)
Claims: 59 in scope, 59 with a verdict row (F18 1, F3 3, ok 55)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  claim_id: "9f5a4b9da9"
  url_or_quote: "Update every vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n now, ... including vCenters already on 9.1.2 or 8.0 U3m, and block vCenter's LDAP, directory RPC, appliance management, SSH and web ports from untrusted networks, because CISA lists CVE-2026-123903 as exploited and Broadcom lists no workaround."
  summary: "The 'because CISA lists CVE-2026-123903 as exploited' rationale does not hold for the population this fire added, vCenters already on 9.1.2 or 8.0 U3m: those builds already carry the CVE-2026-123903 fix (Hive Pro: 'Upgrade to vCenter 8.0 U3m, 9.0.2.0300 or 9.1.2'), and the reason they still need the VMSA-2026-0012 build is CVE-2026-149565, -149566 and -149567, which the advisory rates 'Important' (8.8, 7.2, 7.2) and no cited source reports exploited (brcm.tech QnA: 'Systems running vCenter 9.1.2 or 8.0 U3m from VMSA-2026-0011 still need the update in this advisory'). The action therefore sends already-fixed vCenters into an update 'now' on a reason that is about a different flaw. Split it: unpatched vCenters now (exploited), and vCenters on 9.1.2 or 8.0 U3m to the 0012 build on the regular cycle for the three Important flaws, or state the real reason."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: "cves[CVE-2026-149565/-149566/-149567].affected: \"vCenter 9.1.x, 9.0.x and 8.0 before the VMSA-2026-0012 builds\"; fixed: \"vCenter 9.1.2.0100, 9.0.2.0400, 8.0 U3n (VMSA-2026-0012)\""
  summary: "VMSA-2026-0012's vCenter response matrix (Broadcom 39937) has two more fixed-version rows the entry drops, although its VMSA-2026-0011 rows carry the equivalent VCF line ('VCF 5.2.5 (KB88287)'): 'VMware Cloud Foundation | vCenter | 5.x | ... | Async patch to 8.0 U3n | Async Patching Guide: KB344935', and Telco Cloud Platform / Telco Cloud Infrastructure vCenter rows fixed per KB467817. A VCF 5.x or Telco operator cannot tell from the cves rows, the 2026-12-20 section or actions[0] how to get the fix. Add the VCF 5.x async patch to 8.0 U3n (KB344935) and the Telco KB467817 to the cves fixed fields and the section."
- code: F8
  category: needs-more-research
  class: revision
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  url_or_quote: "**Detection:** telemetry classes are the mail log records ... and the file state on the appliance; Barracuda says it is contacting customers ..."
  summary: "The only change Barracuda's revision declares is 'Updated December 18, 2026, at 5:00 pm EST: Indicators of compromise (IOCs) have been added', with 'To support threat hunting, we are sharing the following indicators of compromise' and a table that classes six hosts as attacker nodes (CN, HK) and 'Operational relay - admin-UI access' / 'recon/port scan'. The new section says IOCs were added, yet Detection, the actions and the defender takeaway still name only mail-log and file-state telemetry; none tells the reader to check ESG web-interface access and perimeter logs against the advisory's indicator table (no IP needs to be repeated). That is the telemetry class the revision supports and the one that survives log removal by the attacker. Add one Detection clause pointing to the advisory's IOC table for web-interface and perimeter logs."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  claim_id: "d693300444"
  url_or_quote: "the Medium-severity Docker-cache path-traversal bug on the same product already covered separately (patched 12 August) ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories))"
  summary: "(low confidence) The cited JFrog page gives CVE-2026-66384 only as 'Medium | ... | <7.146.35; 7.161.0 -> 7.161.16 | 12 Aug 2026 | 12 Aug 2026' (Date Published / Date Updated) and its fix table (7.146.35, 7.161.16); it prints no patch-release date. The stored entry for that CVE calls 12 August the date of 'JFrog's own advisory, published 2026-08-12'. Say 'advisory published 12 August' instead of 'patched 12 August'."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-17/cve-2026-151754-barracuda-email-security-gateway
  claim_id: "384dcf7136"
  url_or_quote: "Barracuda says patch BNSF-40690 has been deployed automatically to ESG appliances, asks customers to confirm that it has been applied and to apply it manually as soon as possible where it has not ([Barracuda, 2026-12-16](https://trust.barracuda.com/security/cve-2026-151754))"
  summary: "(low confidence) The body clause (and the Exposure and Detection clauses beside it) states the advisory's current wording under the publication label 2026-12-16 without naming the revision or the read day, while the new 2026-12-20 section says Barracuda 'now says' it and that the page was updated on 2026-12-18 (the page prints only 'Indicators of compromise (IOCs) have been added'). A reader of the body alone takes the 12-16 advisory to have said 'deployed automatically to ESG appliances'; the prior state of this entry cited the same URL for 'appliances that have automatic patching enabled'. Name 'as updated on 2026-12-18' (or the read day 2026-12-20) in the clause."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  claim_id: "226fc93819"
  url_or_quote: "The EUVD record dates exploitation from 2024-12-05, two years before the CVE was published, and no other cited source gives a start date ([ENISA EUVD, 2026-12-09](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540))"
  summary: "(low confidence) This is a statement about the current state of a living database record, now with neither the revision nor a read day in the prose (the internal improvement dropped 'as updated on 2026-12-10'). The page prints 'Published Dec 9, 2026, 3:39:21 PM, updated Dec 16, 2026, 1:11:55 AM ... Exploited since Dec 5, 2024'. Canonical form for a record revised in place is 'as read on 2026-12-20' or 'updated 2026-12-16'; the same applies to the present-tense 'reads' in the 2026-12-13 section (claim 482971bac6)."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce
  url_or_quote: "As read on 2026-12-16, Broadcom's release notes agree with the advisory for vCenter 9.0.2.0300, which lists CVE-2026-123903 among the flaws it resolves ([Broadcom, 2026-12-18](https://techdocs.broadcom.com/.../vcenter-9-0-2-0300-release-notes.html))"
  summary: "(low confidence) Changed this fire: the citation labels moved from 2026-12-14 to 2026-12-18 (9.0.2.0300 notes) and 2026-12-17 (9.1.2 notes), which are the pages' JSON-LD datePublished values, while the clause still says the notes were read on 2026-12-16, two days before the label. A page published 2026-12-18 cannot have been read on 2026-12-16, so either the metadata date is a re-render date (the pages' own text dates the builds '24 NOV 2026') or the read date is wrong. Reconcile the sentence with the label, for example by dropping 'As read on 2026-12-16' or naming the read day of the copy actually cited."
- code: F11
  category: editorial-advisory
  entry: 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws
  url_or_quote: "The release fixes two session flaws: CVE-2026-115560, the RCE identifier reserved in October and left open by that release"
  summary: "'that release' has no antecedent now that the sentence no longer names the October release (the replaced text read 'the item the October release left open'); the only release in the sentence is 'The release' that fixes the flaw, so the clause can be read as the 8.5.13 release leaving it open. Write 'left open by the October emergency release'."
```

## Retro

Ledger passages for record-summary and uncited claims were often unrelated word-overlap hits (a KEV JSON window for a GreyNoise record summary); each still cost a manual page grep.
The JFrog advisory cached body is 2164 lines and a loose grep alternation flooded the output; a per-CVE section anchor in the pages block would save two calls.
