**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:18:59Z · ended_at=2026-12-31T06:25:08Z · duration_seconds=369

## Verification report: 2026-12-31T0355Z-intel (iter4.s4, role post-fix)

### Deltas

- 2 (Trellix F17): confirmed fixed, credibility 1 and classification in the record fields; CISA KEV rows dated 2026-12-30 for all three CVEs.
- 10 (Samba F11): confirmed fixed, both CVE ids named; DLA-5016-1 and both tracker pages carry the bookworm and trixie versions.
- 14 and 19 (STARFACE revision): confirmed fixed, the clause names the 29 December update and matches the page's 'Update 29.12.' note.
- 15 (DarkSword Deadtag attribution): confirmed fixed, ReconX carries the re-registered tag and Nextgov/FCW names DeadTag.
- 16 (DarkSword network sign): applied; the Detection line's web-log search matches ReconX's step for managed iPhones.
- 31 (Deadtag exposure and fixed releases): confirmed fixed against iVerify.

### F8 Needs more research

#1 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · "DarkSword (iOS 18.4 to 18.7.2) and Coruna (iOS 13 to 17.2.1) can attack as soon as an infected page opens"
  The entry never says what a compromised iPhone loses, or what to do for a phone that visited an infected site, so a log hit under its Detection line leads nowhere. ReconX: 'Once it is inside, it collects messages, saved passwords, location history and crypto wallets' and 'Did you open one of these sites with old software? Update first, then change your important passwords on another device.' Fix: state the theft and that step, e.g. 'the kits take messages, saved passwords, location history and crypto wallets; after a hit, update the phone, then change its passwords from another device'. It can replace 'ReconX does not know how the code got in or who runs it.'

#2 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "Red Hat has released fixed kernels since 2026-12-21 (RHEL 8 4.18.0-553.201.1.el8_10, RHEL 9 5.14.0-741.38.1.el9_9, RHEL 10 6.12.0-264.29.1.el10_3)"
  A branch without a fix is missing. The cited Red Hat record (re-read fresh 31 December) lists 'Red Hat OpenShift Container Platform 4' and '5', packages openshift/ose-rhel-coreos-8, -9 and -10, with fix_state 'Affected' and no release for them. The entry's Exposure names container hosts and the summary says Red Hat has fixed kernels, so an OpenShift team reads that a patch exists for its nodes. Fix: add 'Red Hat lists OpenShift 4 and 5 node images (RHEL CoreOS) as affected, with no fix listed yet' to the analysis (it can replace 'and that Red Hat rates the flaw Important with a preliminary score of 7.8', which cves[] already carries) and 'for RHEL' in the summary.
  class: scope

#3 · 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · "searching DNS and proxy logs from 19 June 2026 for the bucket hostnames it lists"
  The hunt's limit is dropped, so a team with no hit would clear its phones. The same page, under its hunting step: 'No match does not clear a phone. Two other stealers that use the same buckets send their lookups straight to public DNS resolvers, so they may never appear in your DNS logs.' Fix: append '; a search with no match does not clear a phone'.
  class: scope

### F11 Editorial / less-is-more flags

#5 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "techniques: [T1190, T1136.001, T1496]"
  The new Detection line describes a registerPrinter4 request 'carrying a JavaScript `convert` function, `java.lang` or `ProcessBuilder`', and Lupovis' ATT&CK table lists 'T1059.007 JavaScript | convert() in the PaperCut script engine'. No id covers it. Fix: add T1059.007.

#6 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "record 2026-12-31T04:33:35Z summary: '... and Lupovis reports a mining crew using a PaperCut route from 25 December.'"
  The record summary states less than its section, which also asks to 'review every approved card-number script and any unrecognised printers registered since 24 December' after upgrading. Fix: add that clause to the record summary.

#7 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · "title: '... Trellix confirms an exploited zero-day but not which CVE'"
  True of Trellix, but after this update CISA lists all three CVEs as exploited, and neither the title nor the summary says so; the card still reads as if the exploited flaw were unknown. Fix, if wanted: end the title with 'CISA lists all three as exploited' and name the field in the record.

### F17 Classification missing or inconsistent

#4 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 6e743ef387 · "classification: {reliability: A, credibility: 2}; verification: multi-source"
  (low confidence) This fire moved the entry to multi-source on CISA's listing ('based on evidence of active exploitation') and Lupovis' own sensor, but left credibility at 2 ('probably true'), while it raised Trellix to 1 on the same pattern. Fix: credibility 1 and name classification in the record's fields.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 3, advisory: 4)

Coverage: no missed angle found (whole-run checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (F17 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  url_or_quote: "DarkSword (iOS 18.4 to 18.7.2) and Coruna (iOS 13 to 17.2.1) can attack as soon as an infected page opens"
  summary: "The entry never says what a compromised iPhone loses, or what to do for a phone that visited an infected site, so a log hit under its Detection line leads nowhere. ReconX: 'Once it is inside, it collects messages, saved passwords, location history and crypto wallets' and 'Did you open one of these sites with old software? Update first, then change your important passwords on another device.' Fix: state the theft and that step, e.g. 'the kits take messages, saved passwords, location history and crypto wallets; after a hit, update the phone, then change its passwords from another device'. It can replace 'ReconX does not know how the code got in or who runs it.'"
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: "Red Hat has released fixed kernels since 2026-12-21 (RHEL 8 4.18.0-553.201.1.el8_10, RHEL 9 5.14.0-741.38.1.el9_9, RHEL 10 6.12.0-264.29.1.el10_3)"
  summary: "A branch without a fix is missing. The cited Red Hat record (re-read fresh 31 December) lists 'Red Hat OpenShift Container Platform 4' and '5', packages openshift/ose-rhel-coreos-8, -9 and -10, with fix_state 'Affected' and no release for them. The entry's Exposure names container hosts and the summary says Red Hat has fixed kernels, so an OpenShift team reads that a patch exists for its nodes. Fix: add 'Red Hat lists OpenShift 4 and 5 node images (RHEL CoreOS) as affected, with no fix listed yet' to the analysis (it can replace 'and that Red Hat rates the flaw Important with a preliminary score of 7.8', which cves[] already carries) and 'for RHEL' in the summary."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits
  url_or_quote: "searching DNS and proxy logs from 19 June 2026 for the bucket hostnames it lists"
  summary: "The hunt's limit is dropped, so a team with no hit would clear its phones. The same page, under its hunting step: 'No match does not clear a phone. Two other stealers that use the same buckets send their lookups straight to public DNS resolvers, so they may never appear in your DNS logs.' Fix: append '; a search with no match does not clear a phone'."
- code: F17
  category: classification
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "6e743ef387"
  url_or_quote: "classification: {reliability: A, credibility: 2}; verification: multi-source"
  summary: "(low confidence) This fire moved the entry to multi-source on CISA's listing ('based on evidence of active exploitation') and Lupovis' own sensor, but left credibility at 2 ('probably true'), while it raised Trellix to 1 on the same pattern. Fix: credibility 1 and name classification in the record's fields."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "techniques: [T1190, T1136.001, T1496]"
  summary: "The new Detection line describes a registerPrinter4 request 'carrying a JavaScript `convert` function, `java.lang` or `ProcessBuilder`', and Lupovis' ATT&CK table lists 'T1059.007 JavaScript | convert() in the PaperCut script engine'. No id covers it. Fix: add T1059.007."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "record 2026-12-31T04:33:35Z summary: '... and Lupovis reports a mining crew using a PaperCut route from 25 December.'"
  summary: "The record summary states less than its section, which also asks to 'review every approved card-number script and any unrecognised printers registered since 24 December' after upgrading. Fix: add that clause to the record summary."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  url_or_quote: "title: '... Trellix confirms an exploited zero-day but not which CVE'"
  summary: "True of Trellix, but after this update CISA lists all three CVEs as exploited, and neither the title nor the summary says so; the card still reads as if the exploited flaw were unknown. Fix, if wanted: end the title with 'CISA lists all three as exploited' and name the field in the record."
```

## Retro

The 'also:' passages of uncited rows are word-overlap picks (CloudLinux offered for Red Hat fix claims), so each of those needed its own page lookup.
Debian's LTS announcement page is behind a browser check and the jina keys are exhausted, so the DLA date rests on the composer's source.
none further
