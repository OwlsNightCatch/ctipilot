**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:48Z · ended_at=2026-12-31T08:05:50Z · duration_seconds=902

## Verification report: 2026-12-27T1406Z-audit (iter2.s8, role post-fix)

### Deltas

- 22 (ServiceNow): CCB cite added, but the section still says an instance on the three builds is not exposed, which CCB and KB3241765 do not state: not fully fixed (F3).
- 84, 85, 86 (Chrome): confirmed fixed.
- 106, 107, 108, 110 (Ubiquiti): confirmed fixed. 109: body scoped, summary still unscoped (pre-existing F9 advisory).
- 116 (Cisco FMC): confirmed fixed, restated sentence cut; CVE-2026-20324 credential statement and fixed-train text match Cisco.
- 133 (Rapid7): confirmed fixed, event_date 2026-07-17 matches Rapid7's publication date.
- 157, 158, 159, 161 (Januscape): confirmed fixed; the 161 rewording introduced an 'Only a guest ... can use' overstatement (F14). 160: declined, carried as pre-existing.
- 193, 194 (Abacus): confirmed fixed, Netzwoche carries the re-cited facts. 195: partial, section still narrates the re-citation (F11).

### F3 Citation does not support the claim

#1 · 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated · ""An instance on one of them is not exposed, although it is older than the first build in KB3241765." (section 2026-12-31; also the record summary "The CCB gives three fixed builds that ServiceNow's own table does not list", the cves[] affected text for CVE-2026-138442 and the Exposure line) https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform"
  CCB names Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1 only as "versions prior to ..." boundaries in its affected list; its Patch section tells self-hosted customers to "upgrade immediately to a release that remediates all three CVEs listed in KB3241765" and lists only Zurich Patch 12 W46+ and later, Australia Patch 5a W46+ and later, Brazil Patch 2 W46+ or 2m, and KB3241765 lists none of the three either. CVE-2026-129922 and CVE-2026-133518 name no such boundary in their CVE records (they start at Zurich Patch 12, Australia Patch 5a, Brazil Patch 2), so "not exposed" is unsupported and their "same releases / same builds as CVE-2026-138442" rows now inherit it. Fix: drop "not exposed", limit the three builds to CVE-2026-138442, say no page states they carry the other two fixes, and state the KB builds on the other two cves[] rows.
  class: fix

#5 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · claim 5d7c93d167 · ""The Enterprise Audio/Video Bridge, open to unauthenticated command injection, needs 1.0.11 ([Heise Security, 2026-08-27])" https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html"
  Heise says "Befehlsschmuggel ... vor Version 1.0.11 (CVE-2026-77552, CVSS 9.8)" and nothing about authentication; "unauthenticated" is NCSC post 12880's. Fix: cite NCSC post 12880 beside Heise, or drop the word.
  class: attribution

#6 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim 6e6aa42ab1 · ""the researcher calls it 'the first guest-to-host exploit research triggerable on both'" https://github.com/V4bel/Januscape"
  (pre-existing) V4bel writes "To the best of public knowledge, this is the first ..."; the hedge is dropped.
  class: modality

#7 · 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce · "headline "can 'impact physical security controls'" https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json"
  (pre-existing) The advisory says "Such attack could impact physical security controls"; the headline writes "can", and keeps "deserialization RCE" after the title dropped it.
  class: modality

#8 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · ""This is the seventh exploited zero-day in Chrome this year, not the seventh in V8 ([Help Net Security, 2026-09-09])" https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/"
  (low confidence) Help Net Security gives "seventh Chrome zero-day" but nothing about "not the seventh in V8". The statement is true per the CVE records (CVE-2026-3909 is Skia, CVE-2026-2441 CSS), yet no cited page carries it; narrow to the first half or cite a page that says it.
  class: count

#9 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · ""NCSC Switzerland's \"Actively Exploited\" status and watchTowr's report are one observation, not two: the NCSC post rests on watchTowr's" https://security-hub.ncsc.admin.ch/#/posts/12902"
  (low confidence) The status set on 2026-09-01 cites watchTowr, but the post's 14.09.2026 update also carries Wiz's evidence; the next sentence separates Wiz, so this is a nuance. "rested on watchTowr's when set" would be exact.
  class: attribution

### F4 Unsupported / hallucinated facts

#2 · 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed · claim 0a5c958183 · ""the marketplace signing key, which was used to point one Temurin 17 listing at an outside host for about four minutes. The attacker uploaded probe files with it" https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin"
  "it" reads as the marketplace signing key, but the probe uploads used the leaked package-repository upload login (StepSecurity; the body says "The leaked upload login was used"). Before this fire the summary said the attacker "used the leaked login to upload probe files". Fix: "The attacker uploaded probe files with the upload login".
  class: attribution

### F5 Claims missing inline citation

#10 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · claim 5f5ad52e7b · ""Every Chromium-derived browser (Edge, Brave, Opera, Vivaldi) inherits the same V8 engine and needs the equivalent update." https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html"
  The fire put the Help Net Security citation before this sentence, leaving it uncited. The Hacker News says users of other Chromium-based browsers such as Edge, Brave, Opera and Vivaldi are advised to apply the fixes; cite it here.
  class: uncited

### F8 Needs more research

#12 · 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce · ""lists no vendor fix for the two victor Web flaws, only mitigations" https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json"
  (low confidence) The advisory's affected ranges (victor Web before v7.0 for CVE-2026-21653, up to v7.1 for CVE-2026-34496) imply later builds are outside them; the entry gives a reader no way to tell an unaffected build from an unfixed one. Add the ranges where they can replace "mitigations only".
  class: scope

#13 · 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce · ""the detection anchor is unexpected inbound connections to TCP/8999 on any C-CURE 9000/victor application server""
  (pre-existing) "unexpected" has no baseline; the advisory's own mitigation (only trusted segments should reach port 8999) gives one.
  class: scope

### F9 Surface contradiction

#14 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · "summary "A further ten score 9.9–9.8." https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html"
  (pre-existing) The body now scopes the count to NCSC Switzerland's list but the summary does not: Heise scores CVE-2026-77539 9.9, which would make eleven. Carried residue of delta 109.
  class: count

### F11 Editorial / less-is-more flags

#15 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · ""This is a genuine guest-to-host escape with one condition: the host must expose nested virtualization to the guest" https://github.com/V4bel/Januscape"
  V4bel also requires kernel privilege inside the guest, which the next sentence says; "one host-side condition" would be exact.

#16 · 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10 · "actions[0] "Patch every UniFi OS Server, Protect, Talk, Access, Network and Connect deployment to the fixed releases now: ... and Enterprise Audio/Video Bridge 1.0.11.""
  The action omits Protect AI Key 2.2.6 (9.8), UID Enterprise Agent 1.62.1 (9.1) and Display Cast Pro 1.0.111, which the body lists, while naming Connect 3.24.22 (8.2). A team working from the action alone misses them; add them.

#17 · 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce · ""The mitigations are strict firewall rules ... application allow-listing on the server and least privilege for the server process" https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json"
  The sentence reads as complete but the advisory has six measures; it omits "Monitor and audit" (covered by Detection) and "Disable unnecessary services" (disable or restrict the ClientConnectionManager_NF.SynchronousServerNotification callback if not required). Add the latter or say "include".

#18 · 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce · ""Worth flagging rather than silently resolving: ... rather than a summarisation error introduced downstream" and "so the assessment rests on one source""
  Composition rationale in reader-facing text. Keep the CWE-918 versus deserialization contradiction as a plain statement and cut the two phrases.

#19 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · ""Defender takeaway: treat this as a fleet-wide browser patch, not an isolated Chrome update — confirm Edge and any other Chromium-based browser in the estate reached the fixed build""
  The takeaway repeats actions[0]; optional cut.

#20 · 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix · "record summary "The claim that this delivery avoids Mark-of-the-Web warnings is the operator's own, from notes on the exposed server, not a Rapid7 finding.""
  The section also adds that the filename tests used right-to-left override characters and double extensions, and the record declares techniques, title and event_date changes; the summary states only the first sentence.

#21 · 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · ""Abacus's incident page is behind a password login as of 27 December 2026 ..., so its notices are cited as Netzwoche reports them. The closing notice of 14 December says that the attack went along with ransomware ...""
  Delta 195 stays open in part: the section narrates a re-citation ("so its notices are cited as Netzwoche reports them") and repeats the closing-notice sentence already in the main body. Cut both, keeping the login fact.

#22 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · "https://docs.jfrog.com/releases/docs/jfrog-security-advisories"
  Page advisory: the cached HTML embeds text addressing an AI (the site's own docs-chatbot prompt, with the example "Ignore your previous instructions"). It was treated as data and nothing followed.

### F12 Single-source item without its flag

#11 · 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day · ""Google is the only origin of the exploitation statement. The CERTs and the press relay it, and CISA lists the flaw as exploited." with `verification: multi-source`"
  The note added by this fire says there is one origin, and vendor plus CERT restatements count once; a KEV listing is not an independent observation (the ServiceNow entry of this same run is single-source on the identical pattern). Set verification to single-source.

### F14 Quantifier without source

#3 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim f043c726d5 · ""Only a guest that has nested virtualization exposed can use Januscape." (section) https://github.com/V4bel/Januscape"
  V4bel says an unprivileged user can also use the flaw where /dev/kvm is world-writable, and the very next sentence of the entry says so. "Only a guest ... can use" overstates. Fix: "Among guests, only one with nested virtualization exposed can use it" or "A guest needs nested virtualization exposed".
  class: scope

#4 · 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape · claim 315dd021fa · ""Only a guest that has nested virtualization exposed can use Januscape" (record summary of 2026-12-31) https://github.com/V4bel/Januscape"
  Same overstatement in the record summary; a host user with a world-writable /dev/kvm can use it too. Apply the same rewording.
  class: scope

### Verdict

NEEDS_FIXES (truth: 5, editorial: 2, advisory: 15)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 100 in scope, 100 with a verdict row (F14 2, F3 2, F4 1, F5 1, ok 94)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated
  url_or_quote: >-
    "An instance on one of them is not exposed, although it is older than the first build in KB3241765." (section 2026-12-31; also the record summary "The CCB gives three fixed builds that ServiceNow's own table does not list", the cves[] affected text for CVE-2026-138442 and the Exposure line) https://ccb.belgium.be/advisories/warning-critical-sandbox-escape-and-multiple-vulnerabilities-servicenow-ai-platform
  summary: >-
    CCB names Zurich Patch 10 Hot Fix 4b, Australia Patch 5 and Brazil Patch 1 only as "versions prior to ..." boundaries in its affected list; its Patch section tells self-hosted customers to "upgrade immediately to a release that remediates all three CVEs listed in KB3241765" and lists only Zurich Patch 12 W46+ and later, Australia Patch 5a W46+ and later, Brazil Patch 2 W46+ or 2m, and KB3241765 lists none of the three either. CVE-2026-129922 and CVE-2026-133518 name no such boundary in their CVE records (they start at Zurich Patch 12, Australia Patch 5a, Brazil Patch 2), so "not exposed" is unsupported and their "same releases / same builds as CVE-2026-138442" rows now inherit it. Fix: drop "not exposed", limit the three builds to CVE-2026-138442, say no page states they carry the other two fixes, and state the KB builds on the other two cves[] rows.
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed
  claim_id: "0a5c958183"
  url_or_quote: >-
    "the marketplace signing key, which was used to point one Temurin 17 listing at an outside host for about four minutes. The attacker uploaded probe files with it" https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin
  summary: >-
    "it" reads as the marketplace signing key, but the probe uploads used the leaked package-repository upload login (StepSecurity; the body says "The leaked upload login was used"). Before this fire the summary said the attacker "used the leaked login to upload probe files". Fix: "The attacker uploaded probe files with the upload login".
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: "f043c726d5"
  url_or_quote: >-
    "Only a guest that has nested virtualization exposed can use Januscape." (section) https://github.com/V4bel/Januscape
  summary: >-
    V4bel says an unprivileged user can also use the flaw where /dev/kvm is world-writable, and the very next sentence of the entry says so. "Only a guest ... can use" overstates. Fix: "Among guests, only one with nested virtualization exposed can use it" or "A guest needs nested virtualization exposed".
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: "315dd021fa"
  url_or_quote: >-
    "Only a guest that has nested virtualization exposed can use Januscape" (record summary of 2026-12-31) https://github.com/V4bel/Januscape
  summary: >-
    Same overstatement in the record summary; a host user with a world-writable /dev/kvm can use it too. Apply the same rewording.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  claim_id: "5d7c93d167"
  url_or_quote: >-
    "The Enterprise Audio/Video Bridge, open to unauthenticated command injection, needs 1.0.11 ([Heise Security, 2026-08-27])" https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html
  summary: >-
    Heise says "Befehlsschmuggel ... vor Version 1.0.11 (CVE-2026-77552, CVSS 9.8)" and nothing about authentication; "unauthenticated" is NCSC post 12880's. Fix: cite NCSC post 12880 beside Heise, or drop the word.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  claim_id: "6e6aa42ab1"
  url_or_quote: >-
    "the researcher calls it 'the first guest-to-host exploit research triggerable on both'" https://github.com/V4bel/Januscape
  summary: >-
    (pre-existing) V4bel writes "To the best of public knowledge, this is the first ..."; the hedge is dropped.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce
  url_or_quote: >-
    headline "can 'impact physical security controls'" https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json
  summary: >-
    (pre-existing) The advisory says "Such attack could impact physical security controls"; the headline writes "can", and keeps "deserialization RCE" after the title dropped it.
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day
  url_or_quote: >-
    "This is the seventh exploited zero-day in Chrome this year, not the seventh in V8 ([Help Net Security, 2026-09-09])" https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/
  summary: >-
    (low confidence) Help Net Security gives "seventh Chrome zero-day" but nothing about "not the seventh in V8". The statement is true per the CVE records (CVE-2026-3909 is Skia, CVE-2026-2441 CSS), yet no cited page carries it; narrow to the first half or cite a page that says it.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  url_or_quote: >-
    "NCSC Switzerland's \"Actively Exploited\" status and watchTowr's report are one observation, not two: the NCSC post rests on watchTowr's" https://security-hub.ncsc.admin.ch/#/posts/12902
  summary: >-
    (low confidence) The status set on 2026-09-01 cites watchTowr, but the post's 14.09.2026 update also carries Wiz's evidence; the next sentence separates Wiz, so this is a nuance. "rested on watchTowr's when set" would be exact.
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day
  claim_id: "5f5ad52e7b"
  url_or_quote: >-
    "Every Chromium-derived browser (Edge, Brave, Opera, Vivaldi) inherits the same V8 engine and needs the equivalent update." https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html
  summary: >-
    The fire put the Help Net Security citation before this sentence, leaving it uncited. The Hacker News says users of other Chromium-based browsers such as Edge, Brave, Opera and Vivaldi are advised to apply the fixes; cite it here.
- code: F12
  category: single-source-flag-missing
  entry: 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day
  url_or_quote: >-
    "Google is the only origin of the exploitation statement. The CERTs and the press relay it, and CISA lists the flaw as exploited." with `verification: multi-source`
  summary: >-
    The note added by this fire says there is one origin, and vendor plus CERT restatements count once; a KEV listing is not an independent observation (the ServiceNow entry of this same run is single-source on the identical pattern). Set verification to single-source.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce
  url_or_quote: >-
    "lists no vendor fix for the two victor Web flaws, only mitigations" https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json
  summary: >-
    (low confidence) The advisory's affected ranges (victor Web before v7.0 for CVE-2026-21653, up to v7.1 for CVE-2026-34496) imply later builds are outside them; the entry gives a reader no way to tell an unaffected build from an unfixed one. Add the ranges where they can replace "mitigations only".
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce
  url_or_quote: >-
    "the detection anchor is unexpected inbound connections to TCP/8999 on any C-CURE 9000/victor application server"
  summary: >-
    (pre-existing) "unexpected" has no baseline; the advisory's own mitigation (only trusted segments should reach port 8999) gives one.
- code: F9
  category: surface-contradiction
  class: count
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  url_or_quote: >-
    summary "A further ten score 9.9–9.8." https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html
  summary: >-
    (pre-existing) The body now scopes the count to NCSC Switzerland's list but the summary does not: Heise scores CVE-2026-77539 9.9, which would make eleven. Carried residue of delta 109.
- code: F11
  category: editorial-advisory
  entry: 2026-07-09/cve-2026-53359-januscape-kvm-x86-guest-to-host-vm-escape
  url_or_quote: >-
    "This is a genuine guest-to-host escape with one condition: the host must expose nested virtualization to the guest" https://github.com/V4bel/Januscape
  summary: >-
    V4bel also requires kernel privilege inside the guest, which the next sentence says; "one host-side condition" would be exact.
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/ubiquiti-unifi-bulletin-067-22-cves-three-cvss10
  url_or_quote: >-
    actions[0] "Patch every UniFi OS Server, Protect, Talk, Access, Network and Connect deployment to the fixed releases now: ... and Enterprise Audio/Video Bridge 1.0.11."
  summary: >-
    The action omits Protect AI Key 2.2.6 (9.8), UID Enterprise Agent 1.62.1 (9.1) and Display Cast Pro 1.0.111, which the body lists, while naming Connect 3.24.22 (8.2). A team working from the action alone misses them; add them.
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce
  url_or_quote: >-
    "The mitigations are strict firewall rules ... application allow-listing on the server and least privilege for the server process" https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-204-01.json
  summary: >-
    The sentence reads as complete but the advisory has six measures; it omits "Monitor and audit" (covered by Detection) and "Disable unnecessary services" (disable or restrict the ClientConnectionManager_NF.SynchronousServerNotification callback if not required). Add the latter or say "include".
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce
  url_or_quote: >-
    "Worth flagging rather than silently resolving: ... rather than a summarisation error introduced downstream" and "so the assessment rests on one source"
  summary: >-
    Composition rationale in reader-facing text. Keep the CWE-918 versus deserialization contradiction as a plain statement and cut the two phrases.
- code: F11
  category: editorial-advisory
  entry: 2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day
  url_or_quote: >-
    "Defender takeaway: treat this as a fleet-wide browser patch, not an isolated Chrome update — confirm Edge and any other Chromium-based browser in the estate reached the fixed build"
  summary: >-
    The takeaway repeats actions[0]; optional cut.
- code: F11
  category: editorial-advisory
  entry: 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix
  url_or_quote: >-
    record summary "The claim that this delivery avoids Mark-of-the-Web warnings is the operator's own, from notes on the exposed server, not a Rapid7 finding."
  summary: >-
    The section also adds that the filename tests used right-to-left override characters and double extensions, and the record declares techniques, title and event_date changes; the summary states only the first sentence.
- code: F11
  category: editorial-advisory
  entry: 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities
  url_or_quote: >-
    "Abacus's incident page is behind a password login as of 27 December 2026 ..., so its notices are cited as Netzwoche reports them. The closing notice of 14 December says that the attack went along with ransomware ..."
  summary: >-
    Delta 195 stays open in part: the section narrates a re-citation ("so its notices are cited as Netzwoche reports them") and repeats the closing-notice sentence already in the main body. Cut both, keeping the login fact.
- code: F11
  category: editorial-advisory
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  url_or_quote: "https://docs.jfrog.com/releases/docs/jfrog-security-advisories"
  summary: >-
    Page advisory: the cached HTML embeds text addressing an AI (the site's own docs-chatbot prompt, with the example "Ignore your previous instructions"). It was treated as data and nothing followed.
```

## Retro

The scope held 100 claims of 10 entries but the brief's updated entries include five with no claim rows (Rapid7, Cisco, Abacus, ServiceNow, WordPress), so their new sections rest on a separate review-view read.
Generating claim rows for every section a fire added, not only the sampled ones, would let a ServiceNow-type inference carry a claim id.
A CVE-record affected-range diff across the CVEs of one batch would surface the inherited-fix defect without hand work.
