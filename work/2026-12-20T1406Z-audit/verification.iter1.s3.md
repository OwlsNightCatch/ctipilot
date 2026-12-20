**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T16:40:10Z · ended_at=2026-12-20T16:51:16Z · duration_seconds=666

## Verification report: 2026-12-20T1406Z-audit (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 6a7c08f9b5 · "N-able N-central: 33 alleged flaws with public proof-of-concept code, 4EverAble2Shell (Apache Axis CVE-2026-90436) exploited, 2026.4.2 completes the fixes"
  The title states 'completes the fixes' as fact. The release notes (https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/) say only 'This release addresses the remaining security issues identified in the November 9 disclosures, completing the remediation of all reported issues' and the blog (https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available) says 'N-central 2026.4.2 completes remediation of the security issues reported in the November 9 disclosures': a vendor claim, and neither page mentions 4EverAble2Shell, Apache Axis or CVE-2026-90436. The title names 4EverAble2Shell in the same clause, and the entry's own cves[CVE-2026-90436].fixed says 'N-able does not say it fixes the Axis flaw, and the Apache Axis project ... does not expect to release an Axis 1.x fix'. Attribute it ('N-able says 2026.4.2 completes the November 9 remediation') or drop it from the title.
  class: fix

#2 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim ce1e60936a · "says it completes the remediation of the November disclosures"
  The summary (and the record summary) widen N-able's 'November 9 disclosures' (release notes and blog wording) to 'the November disclosures', in a paragraph that has just described the second disclosure of 2026-11-12 (4EverAble2Shell), which neither N-able page names. Keep N-able's 'November 9 disclosures'. The same summary also states 'exploited on at least 21 production servers' flat; the body gives it as Huntback's count.
  class: scope

#6 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · claim 979bd129f5 · "Broadcom's VMSA-2026-0012 of 2026-12-17 fixes three further vCenter flaws, CVE-2026-149565, CVE-2026-149566 and CVE-2026-149567 (CVSS up to 8.8), in vCenter 9.1.2.0100, 9.0.2.0400 and 8.0 U3n, and its fixed vCenter versions also contain the fixes from this advisory"
  The advisory's change log reads '2026-12-17 VMSA-2026-0012 Initial security advisory.' and '2026-12-18 VMSA-2026-0012.1 Updated advisory to add vCenter 9.0.2.0400 (fixed version) in the Response Matrix.' The clause dates the advisory 2026-12-17 and gives 9.0.2.0400 as one of its builds without naming the 2026-12-18 revision (VMSA-2026-0012.1) that added it; the Q&A (https://brcm.tech/vmsa-2026-0012-qna) the next sentence cites still says 'For vCenter 9.0.x, the advisory lists the fix as patch pending'. The same clause's 'its fixed vCenter versions also contain the fixes from this advisory' is stated by the Q&A and the VMSA-2026-0011 README, not by the cited advisory (its 'patches are cumulative' note sits under the ESX/Workstation/Fusion matrix 3a-3j). Name the 2026-12-18 revision for 9.0.2.0400 and cite the Q&A for the inclusion statement. immediate_action and actions[0] carry the same 9.0.2.0400.
  class: revision

#9 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 440c8cfd4e · "A stack-based buffer overflow in the DrayOS DNS response handler (CVE-2026-151937) lets an unauthenticated attacker run code on DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S through a crafted DNS response, UDP from source port 53, sent to the WAN interface."
  The surviving sources (NCSC Ireland PDF and EUVD-2026-156454) say only 'The manipulation results in stack-based buffer overflow. The attack may be launched remotely. The exploit has been released to the public and may be used for attacks.' Code execution, 'unauthenticated', 'crafted DNS response', 'UDP from source port 53' and 'WAN interface' were carried only by the PoC repository, which this fire found at 404 (re-read this pass: 'Target URL returned error 404: Not Found') and whose evidence quote it replaced; the new section and sourcing_note say its technical account 'can no longer be re-read'. The summary (and the title 'a crafted WAN-side DNS response lets an attacker run code', the headline, the Exposure and Detection lines and techniques T1136.001 'adds an administrator account') still assert it as fact with a flat 'lets'. Attribute it to the removed repository ('the repository said ...') or narrow to what NCSC Ireland and VulDB state: a remotely attackable stack-based buffer overflow in the DrayOS DNS Response Handler with a public exploit.
  class: scope

#10 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim f91a357f88 · "The Hacker News updated its report on 2026-12-18: Debian has released fixed kernels for Debian 12 and 13"
  The page's own metadata gives dateModified 2026-12-19T06:07:18Z and its 'Update: No Livepatch for Older Debian Kernels' block carries no date; it says only that CloudLinux 'said on December 18' and 'the latest update on December 18' (the KernelCare feed). The date 2026-12-18 for THN's own revision is on no page. Date the update by what the page states (CloudLinux's statement of 2026-12-18; page modified 2026-12-19) or leave the revision undated.
  class: revision

#12 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim 63455a419e · "fixed the same day in 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 and 7.161.20"
  (low confidence) The cited JFrog advisory page lists the six patched builds and 'Published 28 Aug 2026' but no per-build release date; the only cached page that dates a build is The Hacker News ('Artifactory version 7.161.20 released on August 28, 2026'). This fire removed the self-managed release-notes citation that carried per-build dates, and the JFrog release-notes page cached this fire holds no build list (2030 chars). 'Fixed the same day' for all six builds now rests on no cited page; say 'JFrog's advisory of 2026-08-28 lists' or re-cite per-build release dates.
  class: fix

#13 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim 05da627910 · "Wiz reports that a Groovy user plugin dropped through this flaw survives patching and that a stolen Access `private.key` lets an attacker forge tokens after the upgrade ... ([Wiz Research, 2026-09-10]"
  (low confidence) The Wiz page prints 'September 17, 2026 7PM UTC: Added section on malicious Groovy plugins observed in post-exploitation activity and additional IOCs.' The plugin-survives-patching and private.key statements sit in that added section; the clause labels them with the 2026-09-10 publication date and does not name the 2026-09-17 revision that introduced them (check 8, publisher revisions). Name the revision in the prose.
  class: revision

#14 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim 9a1717934e · "Wiz reports that Groovy user plugins attackers dropped through this flaw survive patching, and that a stolen Access `private.key` lets them forge tokens after the upgrade ... ([Wiz Research, 2026-09-10]"
  (low confidence) Same as the body clause: the content comes from Wiz's 2026-09-17 added section ('Added section on malicious Groovy plugins ...'), cited under the 2026-09-10 label without naming the revision.
  class: revision

### F5 Claims missing inline citation

#3 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 97b03d24cf · ""affected": "N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); a remote-control timing operation without authentication, alteration of Take Control task state, times and audit log entries""
  No cited page carries 'CNA wording: before 2026.4.1 HF3' or 'task state, times': the sources[] hold no CNA/EUVD record for CVE-2026-129276/-129277/-129278 (the cited ones are EUVD-2026-122942, -122961, -122957 and -151498 to -151505). N-able's Hotfix 3 notes list only 'Take Control audit log tampering without authentication' and Huntress 'Unauthenticated tampering with Take Control session records and audit log entries'. The wording is faithful to N-able's CVE record (cve-record read this pass: 'alter the recorded state and times of Take Control remote control tasks'), but this fire removed the operation names for being CNA-only and left these CNA-only details. Cite the CNA record or trim to Huntress's wording.
  class: version

#4 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 68024b9411 · ""affected": "N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); an asset-discovery submission operation without authentication, overwrite of asset data""
  Same gap as CVE-2026-129278: 'CNA wording: before 2026.4.1 HF3' and 'asset-discovery' (derived from the CNA operation name) are on no cited page; Tenable and the Hotfix 3 notes say 'ServerMMS2 asset data submission missing authentication'. Cite the CNA record or use that wording.
  class: version

#5 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 1eea444c0e · ""affected": "N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); a maintenance-action operation without authentication, read and cancel of pending maintenance actions""
  Same gap: Huntress carries the 'reading or cancelling pending maintenance actions' impact, but 'CNA wording: before 2026.4.1 HF3' is on no cited page. Cite the CNA record or drop the parenthetical.
  class: version

#11 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim 819316c357 · "This is a distinct vulnerability from CVE-2026-66384, the Medium-severity, KEV-listed Docker-cache path-traversal bug on the same product already covered separately (patched 12 August)."
  The sentence carries no inline citation for its facts (Medium severity, KEV listing, Docker-cache path traversal, 12 August patch). JFrog's advisory page cited in the same paragraph lists 'CVE-2026-66384 ... Medium ... An authenticated user may write data outside the intended Docker cache path ... 12 Aug 2026' and CISA's KEV feed lists it 'added 2026-08-27' ('JFrog Artifactory Improper Limitation of a Pathname to a Restricted Directory Vulnerability'). Add the JFrog advisory and KEV citations.
  class: uncited

### F8 Needs more research

#8 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "Fixed builds: ... Workstation and Fusion 26H1u1"
  VMSA-2026-0012's response matrix lists Workstation and Fusion 26H1 and 26H1u1 as affected by CVE-2026-149556, -149557 and -149558 (CVSS 9.3 each, Workstation also -149559 to -149564) with fixed version 26H2, and Remote Console 13.1.2 for CVE-2026-149568; the advisory covers 13 CVEs. The update section reports only the three vCenter flaws, and the body still names 26H1u1 as the Workstation/Fusion fixed build, although Workstation, Fusion and VMRC are listed in affected_products. Add the 26H2 / 13.1.2 targets or state that the update concerns vCenter only.

### F9 Surface contradiction

#7 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "Broadcom says 8.0 U3m from the earlier advisory needs no further vCenter update but 9.1.x does ... move vCenter and ESX to the builds above, re-patch any 9.x vCenter that stopped at the earlier advisory's build"
  Supersession (10g): the main analysis was not reconciled with the newest section. The body (second paragraph) still says 8.0 U3m 'needs no further vCenter update', the Defender takeaway says 'move vCenter and ESX to the builds above' (9.1.2, 9.0.2.0300, 8.0 U3m), and the summary says 'vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it'; the 2026-12-20 section, immediate_action and actions[0] say a vCenter on 9.1.2 or 8.0 U3m 'still needs the new update' and the targets are 9.1.2.0100, 9.0.2.0400 and 8.0 U3n. Broadcom's own README for VMSA-2026-0011 now says 'VMSA-2026-0012 resolves additional vCenter issues, and its fixed vCenter versions also contain these fixes.' Reconcile the body paragraph and the takeaway (and the summary's build list) with the new targets.

### F11 Editorial / less-is-more flags

#15 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · "JFrog does publish a workaround (an additional join key), which the takeaway now gives; the claim that the bypass mechanism was withheld is replaced by Wiz's published pattern; ... the EPSS value, a percentage read as a fraction, is removed"
  The record summary (reader-facing) narrates the edit ('the takeaway now gives', 'is replaced by', 'is removed') and names a frontmatter field (EPSS value); the Correction section states none of the EPSS, affected-builds or withheld-mechanism changes. State the current facts (JFrog publishes a workaround; the affected builds follow JFrog's advisory table) or move the field-level changes to an internal record.

#16 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · "Three affected strings no longer name operations only the numbering authority's record carries."
  Record-keeping about cves[].affected wording is not a reader-relevant delta and the Update section does not state it; drop the sentence from the reader-facing summary or make it an internal record.

#17 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · "the affected range is now stated as up to 4.4.6.3, as NCSC Ireland and VulDB's CVE record give it"
  The correction summary narrates the edit ('is now stated'); state the current fact instead (the affected range is up to 4.4.6.3 per NCSC Ireland and VulDB's record, and the PoC repository's lower bounds are no longer verifiable).

#18 · 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce · "the vCenter actions move to those builds."
  The record summary narrates the edit ('the vCenter actions move to those builds'); state the fact the reader acts on (vCenter builds 9.1.2.0100, 9.0.2.0400 and 8.0 U3n carry both advisories' fixes).

### Verdict

NEEDS_FIXES (truth: 5, editorial: 6, advisory: 7)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 57 in scope, 57 with a verdict row (F3 8, F5 4, ok 45)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "fix"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "6a7c08f9b5"
  url_or_quote: "N-able N-central: 33 alleged flaws with public proof-of-concept code, 4EverAble2Shell (Apache Axis CVE-2026-90436) exploited, 2026.4.2 completes the fixes"
  summary: "The title states 'completes the fixes' as fact. The release notes (https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/) say only 'This release addresses the remaining security issues identified in the November 9 disclosures, completing the remediation of all reported issues' and the blog (https://www.n-able.com/blog/continuing-to-strengthen-n-central-version-2026-4-2-now-generally-available) says 'N-central 2026.4.2 completes remediation of the security issues reported in the November 9 disclosures': a vendor claim, and neither page mentions 4EverAble2Shell, Apache Axis or CVE-2026-90436. The title names 4EverAble2Shell in the same clause, and the entry's own cves[CVE-2026-90436].fixed says 'N-able does not say it fixes the Axis flaw, and the Apache Axis project ... does not expect to release an Axis 1.x fix'. Attribute it ('N-able says 2026.4.2 completes the November 9 remediation') or drop it from the title."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "ce1e60936a"
  url_or_quote: "says it completes the remediation of the November disclosures"
  summary: "The summary (and the record summary) widen N-able's 'November 9 disclosures' (release notes and blog wording) to 'the November disclosures', in a paragraph that has just described the second disclosure of 2026-11-12 (4EverAble2Shell), which neither N-able page names. Keep N-able's 'November 9 disclosures'. The same summary also states 'exploited on at least 21 production servers' flat; the body gives it as Huntback's count."
- code: "F5"
  category: "missing-citation"
  class: "version"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "97b03d24cf"
  url_or_quote: "\"affected\": \"N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); a remote-control timing operation without authentication, alteration of Take Control task state, times and audit log entries\""
  summary: "No cited page carries 'CNA wording: before 2026.4.1 HF3' or 'task state, times': the sources[] hold no CNA/EUVD record for CVE-2026-129276/-129277/-129278 (the cited ones are EUVD-2026-122942, -122961, -122957 and -151498 to -151505). N-able's Hotfix 3 notes list only 'Take Control audit log tampering without authentication' and Huntress 'Unauthenticated tampering with Take Control session records and audit log entries'. The wording is faithful to N-able's CVE record (cve-record read this pass: 'alter the recorded state and times of Take Control remote control tasks'), but this fire removed the operation names for being CNA-only and left these CNA-only details. Cite the CNA record or trim to Huntress's wording."
- code: "F5"
  category: "missing-citation"
  class: "version"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "68024b9411"
  url_or_quote: "\"affected\": \"N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); an asset-discovery submission operation without authentication, overwrite of asset data\""
  summary: "Same gap as CVE-2026-129278: 'CNA wording: before 2026.4.1 HF3' and 'asset-discovery' (derived from the CNA operation name) are on no cited page; Tenable and the Hotfix 3 notes say 'ServerMMS2 asset data submission missing authentication'. Cite the CNA record or use that wording."
- code: "F5"
  category: "missing-citation"
  class: "version"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "1eea444c0e"
  url_or_quote: "\"affected\": \"N-central builds before 2026.4 Hotfix 3 (CNA wording: before 2026.4.1 HF3); a maintenance-action operation without authentication, read and cancel of pending maintenance actions\""
  summary: "Same gap: Huntress carries the 'reading or cancelling pending maintenance actions' impact, but 'CNA wording: before 2026.4.1 HF3' is on no cited page. Cite the CNA record or drop the parenthetical."
- code: "F3"
  category: "claim-not-supported"
  class: "revision"
  entry: "2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce"
  claim_id: "979bd129f5"
  url_or_quote: "Broadcom's VMSA-2026-0012 of 2026-12-17 fixes three further vCenter flaws, CVE-2026-149565, CVE-2026-149566 and CVE-2026-149567 (CVSS up to 8.8), in vCenter 9.1.2.0100, 9.0.2.0400 and 8.0 U3n, and its fixed vCenter versions also contain the fixes from this advisory"
  summary: "The advisory's change log reads '2026-12-17 VMSA-2026-0012 Initial security advisory.' and '2026-12-18 VMSA-2026-0012.1 Updated advisory to add vCenter 9.0.2.0400 (fixed version) in the Response Matrix.' The clause dates the advisory 2026-12-17 and gives 9.0.2.0400 as one of its builds without naming the 2026-12-18 revision (VMSA-2026-0012.1) that added it; the Q&A (https://brcm.tech/vmsa-2026-0012-qna) the next sentence cites still says 'For vCenter 9.0.x, the advisory lists the fix as patch pending'. The same clause's 'its fixed vCenter versions also contain the fixes from this advisory' is stated by the Q&A and the VMSA-2026-0011 README, not by the cited advisory (its 'patches are cumulative' note sits under the ESX/Workstation/Fusion matrix 3a-3j). Name the 2026-12-18 revision for 9.0.2.0400 and cite the Q&A for the inclusion statement. immediate_action and actions[0] carry the same 9.0.2.0400."
- code: "F9"
  category: "surface-contradiction"
  entry: "2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce"
  url_or_quote: "Broadcom says 8.0 U3m from the earlier advisory needs no further vCenter update but 9.1.x does ... move vCenter and ESX to the builds above, re-patch any 9.x vCenter that stopped at the earlier advisory's build"
  summary: "Supersession (10g): the main analysis was not reconciled with the newest section. The body (second paragraph) still says 8.0 U3m 'needs no further vCenter update', the Defender takeaway says 'move vCenter and ESX to the builds above' (9.1.2, 9.0.2.0300, 8.0 U3m), and the summary says 'vCenter 9.1.2, 9.0.2.0300 and 8.0 U3m fix it'; the 2026-12-20 section, immediate_action and actions[0] say a vCenter on 9.1.2 or 8.0 U3m 'still needs the new update' and the targets are 9.1.2.0100, 9.0.2.0400 and 8.0 U3n. Broadcom's own README for VMSA-2026-0011 now says 'VMSA-2026-0012 resolves additional vCenter issues, and its fixed vCenter versions also contain these fixes.' Reconcile the body paragraph and the takeaway (and the summary's build list) with the new targets."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce"
  url_or_quote: "Fixed builds: ... Workstation and Fusion 26H1u1"
  summary: "VMSA-2026-0012's response matrix lists Workstation and Fusion 26H1 and 26H1u1 as affected by CVE-2026-149556, -149557 and -149558 (CVSS 9.3 each, Workstation also -149559 to -149564) with fixed version 26H2, and Remote Console 13.1.2 for CVE-2026-149568; the advisory covers 13 CVEs. The update section reports only the three vCenter flaws, and the body still names 26H1u1 as the Workstation/Fusion fixed build, although Workstation, Fusion and VMRC are listed in affected_products. Add the 26H2 / 13.1.2 targets or state that the update concerns vCenter only."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  claim_id: "440c8cfd4e"
  url_or_quote: "A stack-based buffer overflow in the DrayOS DNS response handler (CVE-2026-151937) lets an unauthenticated attacker run code on DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S through a crafted DNS response, UDP from source port 53, sent to the WAN interface."
  summary: "The surviving sources (NCSC Ireland PDF and EUVD-2026-156454) say only 'The manipulation results in stack-based buffer overflow. The attack may be launched remotely. The exploit has been released to the public and may be used for attacks.' Code execution, 'unauthenticated', 'crafted DNS response', 'UDP from source port 53' and 'WAN interface' were carried only by the PoC repository, which this fire found at 404 (re-read this pass: 'Target URL returned error 404: Not Found') and whose evidence quote it replaced; the new section and sourcing_note say its technical account 'can no longer be re-read'. The summary (and the title 'a crafted WAN-side DNS response lets an attacker run code', the headline, the Exposure and Detection lines and techniques T1136.001 'adds an administrator account') still assert it as fact with a flat 'lets'. Attribute it to the removed repository ('the repository said ...') or narrow to what NCSC Ireland and VulDB state: a remotely attackable stack-based buffer overflow in the DrayOS DNS Response Handler with a public exploit."
- code: "F3"
  category: "claim-not-supported"
  class: "revision"
  entry: "2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives"
  claim_id: "f91a357f88"
  url_or_quote: "The Hacker News updated its report on 2026-12-18: Debian has released fixed kernels for Debian 12 and 13"
  summary: "The page's own metadata gives dateModified 2026-12-19T06:07:18Z and its 'Update: No Livepatch for Older Debian Kernels' block carries no date; it says only that CloudLinux 'said on December 18' and 'the latest update on December 18' (the KernelCare feed). The date 2026-12-18 for THN's own revision is on no page. Date the update by what the page states (CloudLinux's statement of 2026-12-18; page modified 2026-12-19) or leave the revision undated."
- code: "F5"
  category: "missing-citation"
  class: "uncited"
  entry: "2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass"
  claim_id: "819316c357"
  url_or_quote: "This is a distinct vulnerability from CVE-2026-66384, the Medium-severity, KEV-listed Docker-cache path-traversal bug on the same product already covered separately (patched 12 August)."
  summary: "The sentence carries no inline citation for its facts (Medium severity, KEV listing, Docker-cache path traversal, 12 August patch). JFrog's advisory page cited in the same paragraph lists 'CVE-2026-66384 ... Medium ... An authenticated user may write data outside the intended Docker cache path ... 12 Aug 2026' and CISA's KEV feed lists it 'added 2026-08-27' ('JFrog Artifactory Improper Limitation of a Pathname to a Restricted Directory Vulnerability'). Add the JFrog advisory and KEV citations."
- code: "F3"
  category: "claim-not-supported"
  class: "fix"
  entry: "2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass"
  claim_id: "63455a419e"
  url_or_quote: "fixed the same day in 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 and 7.161.20"
  summary: "(low confidence) The cited JFrog advisory page lists the six patched builds and 'Published 28 Aug 2026' but no per-build release date; the only cached page that dates a build is The Hacker News ('Artifactory version 7.161.20 released on August 28, 2026'). This fire removed the self-managed release-notes citation that carried per-build dates, and the JFrog release-notes page cached this fire holds no build list (2030 chars). 'Fixed the same day' for all six builds now rests on no cited page; say 'JFrog's advisory of 2026-08-28 lists' or re-cite per-build release dates."
- code: "F3"
  category: "claim-not-supported"
  class: "revision"
  entry: "2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass"
  claim_id: "05da627910"
  url_or_quote: "Wiz reports that a Groovy user plugin dropped through this flaw survives patching and that a stolen Access `private.key` lets an attacker forge tokens after the upgrade ... ([Wiz Research, 2026-09-10]"
  summary: "(low confidence) The Wiz page prints 'September 17, 2026 7PM UTC: Added section on malicious Groovy plugins observed in post-exploitation activity and additional IOCs.' The plugin-survives-patching and private.key statements sit in that added section; the clause labels them with the 2026-09-10 publication date and does not name the 2026-09-17 revision that introduced them (check 8, publisher revisions). Name the revision in the prose."
- code: "F3"
  category: "claim-not-supported"
  class: "revision"
  entry: "2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass"
  claim_id: "9a1717934e"
  url_or_quote: "Wiz reports that Groovy user plugins attackers dropped through this flaw survive patching, and that a stolen Access `private.key` lets them forge tokens after the upgrade ... ([Wiz Research, 2026-09-10]"
  summary: "(low confidence) Same as the body clause: the content comes from Wiz's 2026-09-17 added section ('Added section on malicious Groovy plugins ...'), cited under the 2026-09-10 label without naming the revision."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass"
  url_or_quote: "JFrog does publish a workaround (an additional join key), which the takeaway now gives; the claim that the bypass mechanism was withheld is replaced by Wiz's published pattern; ... the EPSS value, a percentage read as a fraction, is removed"
  summary: "The record summary (reader-facing) narrates the edit ('the takeaway now gives', 'is replaced by', 'is removed') and names a frontmatter field (EPSS value); the Correction section states none of the EPSS, affected-builds or withheld-mechanism changes. State the current facts (JFrog publishes a workaround; the affected builds follow JFrog's advisory table) or move the field-level changes to an internal record."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  url_or_quote: "Three affected strings no longer name operations only the numbering authority's record carries."
  summary: "Record-keeping about cves[].affected wording is not a reader-relevant delta and the Update section does not state it; drop the sentence from the reader-facing summary or make it an internal record."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912"
  url_or_quote: "the affected range is now stated as up to 4.4.6.3, as NCSC Ireland and VulDB's CVE record give it"
  summary: "The correction summary narrates the edit ('is now stated'); state the current fact instead (the affected range is up to 4.4.6.3 per NCSC Ireland and VulDB's record, and the PoC repository's lower bounds are no longer verifiable)."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce"
  url_or_quote: "the vCenter actions move to those builds."
  summary: "The record summary narrates the edit ('the vCenter actions move to those builds'); state the fact the reader acts on (vCenter builds 9.1.2.0100, 9.0.2.0400 and 8.0 U3n carry both advisories' fixes)."
```

## Retro

cves[] rows for HF3 CVEs and the affected-string rewrites rest on CNA records that are not in sources[], so the scope passages pointed at roundups; the cve-record recipe settled them in one call.
Scope passages for the Broadcom pages were windows of long matrix rows; a grep of the advisory change log and Q&A answered the revision and supersession questions faster than the passages.
none: a list of an updated entry's untouched body paragraphs that name a superseded build would let the verifier check supersession from the scope instead of re-reading the entry.
