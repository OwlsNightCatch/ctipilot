**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:06Z · ended_at=2026-12-31T05:17:15Z · duration_seconds=549

## Verification report: 2026-12-31T0355Z-intel (iter1.s8, role first)

### F3 Citation does not support the claim

#6 · 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated · claim 9ac21b41d2 · "OTRS's advisory states that CVE-2026-93584 is currently exploited. ... ([OTRS, 2026-11-23])"
  The exploitation statement is a current state of a page revised in place (date_published 2026-11-23, date_modified 2026-12-30), and the prose names neither the revision nor the read date. A reader takes it that the vendor reported exploitation on 23 November; NCSC-NL reported none on 25 November. Fix: 'OTRS's advisory, revised on 30 December, states ...' (or 'as read on 31 December'), keeping the 2026-11-23 label.
  class: revision

#8 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 1f8b44e512 · "cves[CVE-2026-94182] fixed: "26.0.7; 25.0.14; no 24.x fix""
  Dropped condition on an exploited flaw. The 10 December bulletin says 'Fixed in: PaperCut NG/MF 26.0.7 ...; 25.0.14 ... The Release Station configuration changes in Steps to resolve are also required', and its FAQ says the flaw affects sites that do not use Release Stations. A server on 26.0.7 with default settings reads as fixed. Fix: 'fixed: 26.0.7 / 25.0.14 plus the 10 December Release Station settings; no 24.x fix'.
  class: fix

#9 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 8dadec9f11 · "after upgrading, review unknown printers and card-number scripts added since 24 December"
  Lupovis dates only the printers: 'review the card-number conversion scripts on the approved list and any printers registered since 24 December that you do not recognise'. The entry limits the script review to scripts added since 24 December, so an earlier approved script is skipped. Fix: 'review every approved card-number script, and printers registered since 24 December that you do not recognise'.
  class: date

#14 · 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · claim c68c41b89a, e96b4624d5 · "Upgrade SOGo and SOPE to 5.12.15, not 5.12.14 / Upgrade SOGo and SOPE on every server to 5.12.15 and restart SOGo"
  No page the entry cites says SOPE must be updated: the cited sogo.nu page says only 'Please update both SOGo as soon as possible', and the section never names SOPE. The statement is on the uncited GitHub release https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15: 'Please update both SOGo and SOPE as soon as possible, then restart SOGo.' Fix: add it to sources[] and cite it in the section.
  class: actions

### F4 Unsupported / hallucinated facts

#5 · 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated · claim 93cbc8aa53 · "The vendor's advisory is the only source found; it was revised after publication to state exploitation."
  False: NCSC-NL published advisory NCSC-2026-0515 (https://advisories.ncsc.nl/2026/ncsc-2026-0515-0.pdf) and the alert https://www.ncsc.nl/alerts/kwetsbaarheid-in-otrs-survey-endpoint-update-nodig on 25 November; the alert says 'Er is geen melding van beschikbare bewijsstukken of actieve aanvallen' (no evidence or active attacks reported). Fix: 'Only the vendor's advisory states exploitation; NCSC-NL reported no active attacks on 25 November.' The 25 November status also matters to teams that triaged it then.
  class: scope

### F8 Needs more research

#2 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim b603bee853, 7075324a38 · "Exploitation needs installed translations, which desktops and many servers have. / patch hosts that have translations"
  Dropped condition that decides who is exposed. Wakefield: 'On RHEL and its rebuilds, glibc's own translations aren't needed. `su` and `umount` ship their own, inside the signed util-linux package', and lists 'RHEL 8 family, English install | su | About 1 in 2'. A RHEL admin with no language packs would read the headline and Exposure line as not exposed. Fix: say in the Exposure line that default English RHEL installs are exploitable (Ubuntu server and cloud images without a language pack are not), and drop or reword 'patch hosts that have translations'.
  class: scope

#3 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim 03ff3b836f · "alert on bursts of crashes of `su`, `sudo`, `passwd` or `umount` from one user."
  The detection omits `chfn`, the program Wakefield exploited on two releases in the same table: 'Debian 11 | chfn | About 1 in 9' and 'Ubuntu 20.04 desktop | chfn | About 1 in 5' (Ubuntu 20.04 has no fix listed). A rule built from this line misses those hosts. Fix: add `chfn` to the list.
  class: exploitation

#4 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim 987444c7af · "Patched packages exist for Red Hat, Ubuntu and Debian."
  Branches without a fix are missing. The cited Ubuntu page lists '20.04 LTS focal | Vulnerable' (also 18.04 and 16.04) and the Red Hat page lists RHEL 6 and RHEL 7 glibc as 'Affected' with no fixed package. Wakefield got root on Ubuntu 20.04 desktop. A team on those releases would take the sentence as 'update and done'. Fix: add 'no fix is listed for Ubuntu 20.04 and older or RHEL 7 and older' with the same two citations.
  class: fix

#10 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 8dadec9f11 · "Lupovis says a mining crew had a PaperCut route running from 25 December"
  The one observed exploit request shape is missing from Detection. The cited Lupovis page: an XML-RPC 'print-provider.registerPrinter4 call carrying a JavaScript convert() function' to /rpc/providers/xmlrpc, hunted as a registerPrinter body containing function convert, java.lang or ProcessBuilder. Teams with proxy or WAF body logging can test for the initial exploit. Fix: add one behavioural Detection bullet, citing Lupovis.
  class: exploitation

#11 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim dec062968a · "Check every server for devices nobody added, even servers already checked."
  The new sign is given without what tells it apart. The bulletin says such devices have a random-looking name, are shown as 'Development/Beta Generic Device', and a device-limit-exceeded message may appear. Those words change what an admin looks for. Fix: add them (not the sample device name) to the section sentence or the Detection list, which does not mention devices at all.
  class: actions

#15 · 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · claim e96b4624d5 · "Upgrade SOGo and SOPE on every server to 5.12.15 and restart SOGo"
  The upgrade can break logins and the entry does not say so. The cited release page: with OpenID 'If it is self-signed or comes from a private certificate authority, users will not be able to log in until you add this authority to the trust store', and for SAML2 and CAS 'please test the login before updating a production server'. Administrations with private PKI need this before the change. Fix: one sentence in the section, can replace 'It replaces 5.12.14 as the version to install.'
  class: fix

#17 · 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · claim a44567afa5 · "It recommends iOS 27.3.1, or 18.7.13 where iOS 27 cannot run, and hunting DNS and proxy logs from June 2026."
  Three decision facts of the cited post are lost. (1) 'Older iPhones need iOS 16.7.16 or iOS 15.8.8'. (2) Who is exposed: one loader 'covers iOS 18.0 to 18.7 and also names files for iOS 26', 'other DarkSword-based kits began trying public iOS 27 exploits in late December', while the entry's Exposure starts at 18.4. (3) The hunt names logs and no sign: the post says search for its storage-bucket hostnames. Fix: add the older-phone releases, the 18.0 floor and 'for the bucket hostnames iVerify lists'.
  class: version

### F11 Editorial / less-is-more flags

#7 · 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated · claim 2b06f745f6 · "Triage: real survey links carry a key that the system issued; SQL syntax or many keys from one source are the sign."
  The first half repeats the Detection line ('requests whose key is not one your surveys issued'). Fix: merge into one Detection line and keep 'SQL syntax or many keys from one source'.

#12 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · "record 2026-12-31T04:33:35Z summary: CISA added CVE-2026-94182, CVE-2026-160616, CVE-2026-160618 and CVE-2026-160619 to its exploited catalogue on 30 December."
  The record summary states less than its section, which also reports the vendor's 30 and 31 December revisions (new device sign, version 24 fallback to 25.0.15) and the Lupovis mining route from 25 December. Fix: add them to the summary.

#13 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim a0f4055f9d · "CISA lists four PaperCut NG and MF flaws as exploited since 30 December 2026."
  Reads as 'exploited since 30 December', although attacks predate the fix. Fix: 'Since 30 December CISA lists four PaperCut NG and MF flaws as exploited.' Also: the added Lupovis behaviour (cryptomining, T1496) is not in techniques[].

#16 · 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · claim 5151839ffd · "the separate exploited file read, tracked in its [own entry](2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported)"
  Workflow wording in reader-facing text. Fix: 'the separate [exploited file read](2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported)'.

#19 · 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · "record 2026-12-31T04:47:44Z summary ends at 'France and Germany among those with many.'"
  The record summary omits the section's second sentence (update and hunting advice). The new behaviour, a server list hidden in images on public cloud storage (T1102.001, T1027.003), is also not in techniques[].

### F13 Analytical link as fact

#18 · 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · claim 40273d8130 · "saw thousands of infected iPhones in more than 90 countries in late December"
  (low confidence) The post never mentions DeadTag and counts phones sending to the servers of the whole kit (36 channels, both the P7 and the Coruna-derived stealer). Under the DeadTag entry a reader can take these as DeadTag victims of the P7 stealer. Fix: 'across all customers of the kit, not only DeadTag'.

### F14 Quantifier without source

#1 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim b09085a805 · "No public proof-of-concept had been released (BleepingComputer, 2026-12-30)"
  The page speaks only of Wakefield's own exploit: 'write a proof-of-concept exploit that hasn't been released yet'. The entry turns that into an absolute, undated 'no public proof-of-concept'. Fix: 'Wakefield had not released its own proof-of-concept as of 30 December'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 6, editorial: 7, advisory: 6)

Coverage: no missed angle found in shard scope (whole-run checks 19 and 20 belong to shard s1)
Claims: 51 in scope, 51 with a verdict row (F14 1, F3 5, F4 1, ok 44)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "b09085a805"
  url_or_quote: "No public proof-of-concept had been released (BleepingComputer, 2026-12-30)"
  summary: "The page speaks only of Wakefield's own exploit: 'write a proof-of-concept exploit that hasn't been released yet'. The entry turns that into an absolute, undated 'no public proof-of-concept'. Fix: 'Wakefield had not released its own proof-of-concept as of 30 December'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "b603bee853, 7075324a38"
  url_or_quote: "Exploitation needs installed translations, which desktops and many servers have. / patch hosts that have translations"
  summary: "Dropped condition that decides who is exposed. Wakefield: 'On RHEL and its rebuilds, glibc's own translations aren't needed. `su` and `umount` ship their own, inside the signed util-linux package', and lists 'RHEL 8 family, English install | su | About 1 in 2'. A RHEL admin with no language packs would read the headline and Exposure line as not exposed. Fix: say in the Exposure line that default English RHEL installs are exploitable (Ubuntu server and cloud images without a language pack are not), and drop or reword 'patch hosts that have translations'."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "03ff3b836f"
  url_or_quote: "alert on bursts of crashes of `su`, `sudo`, `passwd` or `umount` from one user."
  summary: "The detection omits `chfn`, the program Wakefield exploited on two releases in the same table: 'Debian 11 | chfn | About 1 in 9' and 'Ubuntu 20.04 desktop | chfn | About 1 in 5' (Ubuntu 20.04 has no fix listed). A rule built from this line misses those hosts. Fix: add `chfn` to the list."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "987444c7af"
  url_or_quote: "Patched packages exist for Red Hat, Ubuntu and Debian."
  summary: "Branches without a fix are missing. The cited Ubuntu page lists '20.04 LTS focal | Vulnerable' (also 18.04 and 16.04) and the Red Hat page lists RHEL 6 and RHEL 7 glibc as 'Affected' with no fixed package. Wakefield got root on Ubuntu 20.04 desktop. A team on those releases would take the sentence as 'update and done'. Fix: add 'no fix is listed for Ubuntu 20.04 and older or RHEL 7 and older' with the same two citations."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated
  claim_id: "93cbc8aa53"
  url_or_quote: "The vendor's advisory is the only source found; it was revised after publication to state exploitation."
  summary: "False: NCSC-NL published advisory NCSC-2026-0515 (https://advisories.ncsc.nl/2026/ncsc-2026-0515-0.pdf) and the alert https://www.ncsc.nl/alerts/kwetsbaarheid-in-otrs-survey-endpoint-update-nodig on 25 November; the alert says 'Er is geen melding van beschikbare bewijsstukken of actieve aanvallen' (no evidence or active attacks reported). Fix: 'Only the vendor's advisory states exploitation; NCSC-NL reported no active attacks on 25 November.' The 25 November status also matters to teams that triaged it then."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated
  claim_id: "9ac21b41d2"
  url_or_quote: "OTRS's advisory states that CVE-2026-93584 is currently exploited. ... ([OTRS, 2026-11-23])"
  summary: "The exploitation statement is a current state of a page revised in place (date_published 2026-11-23, date_modified 2026-12-30), and the prose names neither the revision nor the read date. A reader takes it that the vendor reported exploitation on 23 November; NCSC-NL reported none on 25 November. Fix: 'OTRS's advisory, revised on 30 December, states ...' (or 'as read on 31 December'), keeping the 2026-11-23 label."
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated
  claim_id: "2b06f745f6"
  url_or_quote: "Triage: real survey links carry a key that the system issued; SQL syntax or many keys from one source are the sign."
  summary: "The first half repeats the Detection line ('requests whose key is not one your surveys issued'). Fix: merge into one Detection line and keep 'SQL syntax or many keys from one source'."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "1f8b44e512"
  url_or_quote: "cves[CVE-2026-94182] fixed: \"26.0.7; 25.0.14; no 24.x fix\""
  summary: "Dropped condition on an exploited flaw. The 10 December bulletin says 'Fixed in: PaperCut NG/MF 26.0.7 ...; 25.0.14 ... The Release Station configuration changes in Steps to resolve are also required', and its FAQ says the flaw affects sites that do not use Release Stations. A server on 26.0.7 with default settings reads as fixed. Fix: 'fixed: 26.0.7 / 25.0.14 plus the 10 December Release Station settings; no 24.x fix'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "8dadec9f11"
  url_or_quote: "after upgrading, review unknown printers and card-number scripts added since 24 December"
  summary: "Lupovis dates only the printers: 'review the card-number conversion scripts on the approved list and any printers registered since 24 December that you do not recognise'. The entry limits the script review to scripts added since 24 December, so an earlier approved script is skipped. Fix: 'review every approved card-number script, and printers registered since 24 December that you do not recognise'."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "8dadec9f11"
  url_or_quote: "Lupovis says a mining crew had a PaperCut route running from 25 December"
  summary: "The one observed exploit request shape is missing from Detection. The cited Lupovis page: an XML-RPC 'print-provider.registerPrinter4 call carrying a JavaScript convert() function' to /rpc/providers/xmlrpc, hunted as a registerPrinter body containing function convert, java.lang or ProcessBuilder. Teams with proxy or WAF body logging can test for the initial exploit. Fix: add one behavioural Detection bullet, citing Lupovis."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "dec062968a"
  url_or_quote: "Check every server for devices nobody added, even servers already checked."
  summary: "The new sign is given without what tells it apart. The bulletin says such devices have a random-looking name, are shown as 'Development/Beta Generic Device', and a device-limit-exceeded message may appear. Those words change what an admin looks for. Fix: add them (not the sample device name) to the section sentence or the Detection list, which does not mention devices at all."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  url_or_quote: "record 2026-12-31T04:33:35Z summary: CISA added CVE-2026-94182, CVE-2026-160616, CVE-2026-160618 and CVE-2026-160619 to its exploited catalogue on 30 December."
  summary: "The record summary states less than its section, which also reports the vendor's 30 and 31 December revisions (new device sign, version 24 fallback to 25.0.15) and the Lupovis mining route from 25 December. Fix: add them to the summary."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "a0f4055f9d"
  url_or_quote: "CISA lists four PaperCut NG and MF flaws as exploited since 30 December 2026."
  summary: "Reads as 'exploited since 30 December', although attacks predate the fix. Fix: 'Since 30 December CISA lists four PaperCut NG and MF flaws as exploited.' Also: the added Lupovis behaviour (cryptomining, T1496) is not in techniques[]."
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through
  claim_id: "c68c41b89a, e96b4624d5"
  url_or_quote: "Upgrade SOGo and SOPE to 5.12.15, not 5.12.14 / Upgrade SOGo and SOPE on every server to 5.12.15 and restart SOGo"
  summary: "No page the entry cites says SOPE must be updated: the cited sogo.nu page says only 'Please update both SOGo as soon as possible', and the section never names SOPE. The statement is on the uncited GitHub release https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15: 'Please update both SOGo and SOPE as soon as possible, then restart SOGo.' Fix: add it to sources[] and cite it in the section."
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through
  claim_id: "e96b4624d5"
  url_or_quote: "Upgrade SOGo and SOPE on every server to 5.12.15 and restart SOGo"
  summary: "The upgrade can break logins and the entry does not say so. The cited release page: with OpenID 'If it is self-signed or comes from a private certificate authority, users will not be able to log in until you add this authority to the trust store', and for SAML2 and CAS 'please test the login before updating a production server'. Administrations with private PKI need this before the change. Fix: one sentence in the section, can replace 'It replaces 5.12.14 as the version to install.'"
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through
  claim_id: "5151839ffd"
  url_or_quote: "the separate exploited file read, tracked in its [own entry](2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported)"
  summary: "Workflow wording in reader-facing text. Fix: 'the separate [exploited file read](2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported)'."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits
  claim_id: "a44567afa5"
  url_or_quote: "It recommends iOS 27.3.1, or 18.7.13 where iOS 27 cannot run, and hunting DNS and proxy logs from June 2026."
  summary: "Three decision facts of the cited post are lost. (1) 'Older iPhones need iOS 16.7.16 or iOS 15.8.8'. (2) Who is exposed: one loader 'covers iOS 18.0 to 18.7 and also names files for iOS 26', 'other DarkSword-based kits began trying public iOS 27 exploits in late December', while the entry's Exposure starts at 18.4. (3) The hunt names logs and no sign: the post says search for its storage-bucket hostnames. Fix: add the older-phone releases, the 18.0 floor and 'for the bucket hostnames iVerify lists'."
- code: F13
  category: analytical-link-as-fact
  entry: 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits
  claim_id: "40273d8130"
  url_or_quote: "saw thousands of infected iPhones in more than 90 countries in late December"
  summary: "(low confidence) The post never mentions DeadTag and counts phones sending to the servers of the whole kit (36 channels, both the P7 and the Coruna-derived stealer). Under the DeadTag entry a reader can take these as DeadTag victims of the P7 stealer. Fix: 'across all customers of the kit, not only DeadTag'."
- code: F11
  category: editorial-advisory
  entry: 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits
  url_or_quote: "record 2026-12-31T04:47:44Z summary ends at 'France and Germany among those with many.'"
  summary: "The record summary omits the section's second sentence (update and hunting advice). The new behaviour, a server list hidden in images on public cloud storage (T1102.001, T1027.003), is also not in techniques[]."
```

## Retro

The sogo.nu release page drops 'and SOPE' from the update sentence; the GitHub release has it, so compose should cite the fuller copy when two exist.
The Ubuntu status table and ESM rows needed raw-HTML parsing; a per-release status recipe for ubuntu.com CVE pages would make branch-without-fix checks one call.
none else
