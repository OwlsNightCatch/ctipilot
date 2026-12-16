**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:48:37Z · ended_at=2026-12-16T05:56:22Z · duration_seconds=465

## Verification report: 2026-12-16T0355Z-intel (iter4.s5, role post-fix)

### Deltas

- F3 4 (Brotli Schneider label): confirmed fixed. CSAF ICSA-26-349-03 revision history gives rev 1 Original Release 2026-12-08 and rev 2 CISA Republication 2026-12-15; cves.fixed says "advisory of 2026-12-08, republished by CISA on 2026-12-15".
- F3 12 (FMC CVE-2026-20316 clause label): confirmed fixed. KEV feed lists CVE-2026-20316 dateAdded 2026-07-29, the clause and label read 2026-07-29, and a matching sources[] record dated 2026-07-29 exists.
- F3 13 (FMC license.tmp hedge): confirmed fixed. The action now reads "may indicate the chain was exploited", matching Cisco "this vulnerability may have been exploited" and the TAC direction.
- F3 14 (FMC flat "lets", declined): accepted. VulnCheck, cited in the body, runs the injected script as root ("runs the script as root"), and KEV confirms exploitation, so the flat statement rests on a cited demonstration; not re-raised.
- F3 16 (FMC advisory label convention, declined as pre-existing): the first-paragraph 2026-08-03 label is untouched; the label this fire added at the v2.3/v2.4 clause (2026-09-16, the page's Last Updated) is raised as a low-confidence date finding on d4efc145f3.
- F8 23 (DrayTek cvss null): confirmed fixed. cvss stays null and the sourcing_note says NCSC Ireland's CVSS field reads "1:10" (PDF text layer: "CVSS Score 1:10"); the note is two sentences of provenance, and the 2026-11-30 label is verified against the repository commit history (Initial public release 2026-11-30T12:14:55Z).

### F3 Citation does not support the claim

#1 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · "summary: "Secure Workload (22.14.0, February 2027)" ([Cisco advisory] https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)"
  The frontmatter summary (unchanged since the earlier fire, and not among the fields this record declares) gives the Secure Workload fix as 22.14.0. Read fresh in this iteration, the advisory is at Version 1.17 (Last Updated 2026 December 9 18:24 GMT; revision row "1.17 Updated fixed release number and added bug ID for Secure Workload. Affected Products Final 2026-DEC-09") and its table now reads "Secure Workload [CSCwx48975] 4.1.x (Feb 2027)"; the string 22.14 appears nowhere on the page. The summary is read against the newest state of its page, so 22.14.0 is superseded. Replace it with "4.1.x, February 2027" (Cisco, version 1.17 of 2026-12-09) and declare summary in the record fields (the 2026-11-29 section is a dated snapshot and can stay).
  class: revision

#2 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim d4efc145f3 · "v2.3 and v2.4 on 2026-08-05 ([Cisco PSIRT, 2026-09-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2))"
  (low confidence) The facts of the clause hold (revision table: 2.0 to 2.2 2026-JUL-31, 2.3 and 2.4 2026-AUG-05), but the label added in this fire, 2026-09-16, is the page's Last Updated date; the page prints "First Published: 2026 March 4". A page revised in place keeps its publication date as the label and the prose names the revisions, which this clause already does. The same URL carries three different dates in the entry (sources[] 2026-08-03, first paragraph 2026-08-03, this label 2026-09-16). Same root as the pre-existing 2026-08-03 label that was declined for the audit; relabel this one 2026-03-04 if that is touched.
  class: date

#3 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim a31dc8fb47 · "the attackers also reached critical domain infrastructure by a path Sophos could not establish"
  (low confidence) Sophos states the route: "moved laterally into critical domain infrastructure via multiple administrative accounts the threat actors had likely compromised". What it could not establish is whether the implant or the tunnel enabled that activity ("Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity, so it is possible the threat actors used alternative backdoor access channels"). "By a path Sophos could not establish" turns an unknown enabling channel into an unknown path; the section states it correctly. Reword to "through administrative accounts Sophos believes were compromised, without telemetry showing whether the implant or the tunnel enabled it".
  class: modality

#5 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 8d3a46aadf · "ships a working proof of concept whose demonstrated action adds an administrator account and which modifies persistent configuration"
  (low confidence) The README bounds the demonstration: "The PoC in this repository uses the DrayTek Vigor2962 firmware version 4.4.6.3 as the reference target", "use a fresh emulation image for repeated rounds", and "The stack addresses must be verified against the device firmware" (the run steps boot a bundled QEMU image). The entry says "working proof of concept" for all five models with no mention that it was shown against an emulated Vigor2962 4.4.6.3 image, which is what a responder needs to judge how close this is to a field exploit. State the bound ("demonstrated against an emulated Vigor2962 4.4.6.3 image; the repository says the same functions exist in the Vigor3910 and Vigor3912 images") or drop "working".
  class: scope

### F18 Action-item discipline

#4 · 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix · claim 4cc29c5ab5 · "Also check each FMC for local accounts no administrator created, unexpected crontab entries and recurring outbound beacons, which Sophos found on compromised FMCs."
  (low confidence) The first sentence of this action is the bounded compromise check on named systems with a named artifact and is correct (hedge now matches Cisco: "may have been exploited"). The added second sentence restates the Defender takeaway almost word for word ("local accounts nobody created, unexpected cron entries or recurring outbound beacons") and the section's closing cron sentence, and "recurring outbound beacons" is an open-ended telemetry hunt rather than a host artifact. Keep the license.tmp check as the action and leave the Sophos indicators to the Detection and takeaway text.
  class: actions

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 4)

Coverage: no missed angle found
Claims: 38 in scope, 38 with a verdict row (F18 1, F3 3, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  url_or_quote: 'summary: "Secure Workload (22.14.0, February 2027)" ([Cisco advisory] https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-oct2026-node-js-Jj3SQ19u)'
  summary: The frontmatter summary (unchanged since the earlier fire, and not among the fields this record declares) gives the Secure Workload fix as 22.14.0. Read fresh in this iteration, the advisory is at Version 1.17 (Last Updated 2026 December 9 18:24 GMT; revision row "1.17 Updated fixed release number and added bug ID for Secure Workload. Affected Products Final 2026-DEC-09") and its table now reads "Secure Workload [CSCwx48975] 4.1.x (Feb 2027)"; the string 22.14 appears nowhere on the page. The summary is read against the newest state of its page, so 22.14.0 is superseded. Replace it with "4.1.x, February 2027" (Cisco, version 1.17 of 2026-12-09) and declare summary in the record fields (the 2026-11-29 section is a dated snapshot and can stay).
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: d4efc145f3
  url_or_quote: v2.3 and v2.4 on 2026-08-05 ([Cisco PSIRT, 2026-09-16](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2))
  summary: '(low confidence) The facts of the clause hold (revision table: 2.0 to 2.2 2026-JUL-31, 2.3 and 2.4 2026-AUG-05), but the label added in this fire, 2026-09-16, is the page''s Last Updated date; the page prints "First Published: 2026 March 4". A page revised in place keeps its publication date as the label and the prose names the revisions, which this clause already does. The same URL carries three different dates in the entry (sources[] 2026-08-03, first paragraph 2026-08-03, this label 2026-09-16). Same root as the pre-existing 2026-08-03 label that was declined for the audit; relabel this one 2026-03-04 if that is touched.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: a31dc8fb47
  url_or_quote: the attackers also reached critical domain infrastructure by a path Sophos could not establish
  summary: '(low confidence) Sophos states the route: "moved laterally into critical domain infrastructure via multiple administrative accounts the threat actors had likely compromised". What it could not establish is whether the implant or the tunnel enabled that activity ("Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity, so it is possible the threat actors used alternative backdoor access channels"). "By a path Sophos could not establish" turns an unknown enabling channel into an unknown path; the section states it correctly. Reword to "through administrative accounts Sophos believes were compromised, without telemetry showing whether the implant or the tunnel enabled it".'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix
  claim_id: 4cc29c5ab5
  url_or_quote: Also check each FMC for local accounts no administrator created, unexpected crontab entries and recurring outbound beacons, which Sophos found on compromised FMCs.
  summary: '(low confidence) The first sentence of this action is the bounded compromise check on named systems with a named artifact and is correct (hedge now matches Cisco: "may have been exploited"). The added second sentence restates the Defender takeaway almost word for word ("local accounts nobody created, unexpected cron entries or recurring outbound beacons") and the section''s closing cron sentence, and "recurring outbound beacons" is an open-ended telemetry hunt rather than a host artifact. Keep the license.tmp check as the action and leave the Sophos indicators to the Detection and takeaway text.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912
  claim_id: 8d3a46aadf
  url_or_quote: ships a working proof of concept whose demonstrated action adds an administrator account and which modifies persistent configuration
  summary: '(low confidence) The README bounds the demonstration: "The PoC in this repository uses the DrayTek Vigor2962 firmware version 4.4.6.3 as the reference target", "use a fresh emulation image for repeated rounds", and "The stack addresses must be verified against the device firmware" (the run steps boot a bundled QEMU image). The entry says "working proof of concept" for all five models with no mention that it was shown against an emulated Vigor2962 4.4.6.3 image, which is what a responder needs to judge how close this is to a field exploit. State the bound ("demonstrated against an emulated Vigor2962 4.4.6.3 image; the repository says the same functions exist in the Vigor3910 and Vigor3912 images") or drop "working".'
```

## Retro

The Cisco advisory page the Brotli entry cites had moved to version 1.17 after the entry's last update; only a fresh read of the cached page's revision table (not the claim passages) surfaced it, so a scope row for the entry summary would have caught it sooner.
Passages for the FMC and DrayTek claims matched well; the Pro-face and cves[] rows needed the CSAF parsed as JSON, which the scope does not offer.
none
