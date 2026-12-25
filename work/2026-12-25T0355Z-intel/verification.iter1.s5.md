**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T04:33:03Z · ended_at=2026-12-25T04:38:18Z · duration_seconds=315

## Verification report: 2026-12-25T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#3 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · claim 34c70ae7d0 · "summary: 'Ubuntu 26.10 installs it by default ... No use has been reported.'"
  Apiiro (oss-sec 1324) says 'The Ubuntu 26.10 desktop manifest and the 27.04 daily desktop manifest both list anacron 2.3-50ubuntu1, so it is installed by default there': the summary drops 'desktop' and widens it to every 26.10 install. Also 'No use has been reported' is on no cited page and nowhere in the body. Fix: 'Ubuntu 26.10 desktop installs it by default'; drop the last sentence or reword it as what the cited posts say (the payload is unknown).
  class: scope

#4 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · claim 2ef1e5921d · "**Exposure:** 'Hosts and images with anacron 2.3-46 through 2.3-53, including Ubuntu 26.10 ... (oss-security 1324)'"
  The cited post (1324) does not contain '2.3-46' or the range (grep of extract and raw page: 0 hits); it names only 2.3-53 and 2.3-50ubuntu1. The range is on https://seclists.org/oss-sec/2026/q4/1312 ('affecting versions 2.3-46 through 2.3-53'). Fix: cite 1312 for the range and 1324 for the desktop default.
  class: version

#5 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · claim 10dd6f9c89 · "**Detection:** 'After a match anacron appends mail headers and output to the trigger file'"
  The cited post says anacron 'appends mail headers, a Message-ID line with the base64 hash, and the payload text' and that 'If the payload prints anything, the output overwrites the start of the file, so hashing the first 4096 bytes can fail too'. Output is not appended, and the warning a detection engineer needs is lost. Fix: say the headers, Message-ID line and payload text are appended, and payload output overwrites the start, so hashing the first 4 KB can miss it.
  class: exploitation

### F4 Unsupported / hallucinated facts

#1 · 2026-12-25/cleverreach-data-theft-dkim-keys-and-api-tokens · claim 7f651c9cd6 · "title: 'CleverReach data theft: intruders exploited an unknown flaw and reached customer data, DKIM keys and API tokens'"
  The only cited page never says data was stolen, copied or exfiltrated. It says the intruders briefly gained access ('kurzfristig Zugriff ... verschafft'), that this access affected personal data, and informs 'vorsorglich über etwaige Zugriffe auf diese Daten' (as a precaution, about possible access). Fix: 'CleverReach breach: ...' or 'CleverReach intrusion: ...' in the title, and drop 'data theft' from the new registry record's name too (coverage_lookup shows 'CleverReach data theft').
  class: modality

#2 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · claim c7d2547ad1 · "headline: 'check Debian testing, unstable and Ubuntu 26.10 hosts'"
  None of the six cited pages says Debian testing is affected (the Debian news item covers the unstable upload only; Apiiro names 'Raspbian testing'). The fact is true: https://tracker.debian.org/pkg/anacron (read in this pass) lists 'testing: 2.3-53' and a pending '2.3-53 to 2.3-53.1' migration. Fix: add that page to sources[] and state it in the body.
  class: scope

### F8 Needs more research

#6 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · "'Exploiting it needs a user able to create that file, and the CNA record scores it 7.0'"
  The same cited EUVD/CNA text gives the mitigating factor that decides how urgent this is, and the entry drops it everywhere: 'the content that matches the specific hash may realistically only be known by the backdoor's author'. A reader now takes any local user to be able to fire it. Fix: add that sentence, attributed to the CNA record, to the body (and a short form to the summary).
  class: exploitation

#7 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · "title 'backdoor in Debian and Ubuntu packages'; Exposure and summary name no Debian release"
  The entry never says whether Debian stable is affected, the first question of anyone running Debian servers. https://tracker.debian.org/pkg/anacron (read in this pass) lists 'o-o-stable: 2.3-30 oldstable: 2.3-36 stable: 2.3-43 testing: 2.3-53 unstable: 2.3-53.1': all three stable releases are below the 2.3-46 range, and testing still held 2.3-53 on 25 December (the fix had not migrated). Fix: state both in Exposure and summary, citing that page.
  class: version

#11 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · "**Detection:** 'hunt for commands spawned by the web-server processes of AWV and the MiCollab Client Service'"
  The update reports attempts against CVE-2026-155121 in NuPoint Unified Messaging, but the Detection and Exposure lines still name only AWV/conferencing and the Client Service, so a responder following them does not look at the component now being probed. Add NuPoint to both. Previdian's page (cached) also lists an unverified PoC described as 'NuPoint DWR sleep PoC (RecordingUtils.installRecordingFile)', a possible web-log pivot if labelled unverified.
  class: exploitation

### F11 Editorial / less-is-more flags

#8 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · "sourcing_note: 'What the backdoor's payload does is unknown, because only its hash is embedded.'"
  This is a content statement the body already carries, not provenance. Replace with two sentences on the sourcing: Google's disclosure on oss-security, Debian Security's revert, Apiiro's binary test and Chainguard's Ubuntu status.

#9 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · "references: ['2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root']"
  The referenced entry is a Linux NFS server kernel heap overflow; it shares only the Debian and Ubuntu product entities with this backdoor and nothing cited relates them. Remove the reference.

#10 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · "'look in the temporary directory for a file of its that has grown past 4 KB'; techniques [T1195.002, T1554, T1053]"
  'a file of its' is unclear and the check is not executable as written: name anacron's temporary-file pattern (/tmp/anacron-*, on posts 1312 and 1324; a naming pattern of the program, not an indicator). The body also says the backdoor 'keeps the job out of the logs' with no technique id for it (T1564 Hide Artifacts).

#12 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim 570ddc8ad6 · "record 2026-12-25T04:29:12Z summary: '...; treat internet-facing MiCollab as targeted for it too.'"
  The record summary states more than its section (advice the section does not give) and less (it omits the unverified public PoC that the same record added to cves[] as poc-public). Make it match the section.

#13 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · "section: 'first on 24 December ... ([Previdian, 2026-12-18])'; sourcing_note: 'Mitel is the vendor and the exploitation statement is its own'"
  The citation is dated six days before the observations it carries: name the page state in the prose ('Previdian's page, updated 25 December, ...'). The sourcing_note could also say that the attempts on CVE-2026-155121 rest on Previdian's sensors alone.
  class: revision

#14 · 2026-12-25/cleverreach-data-theft-dkim-keys-and-api-tokens · claim e53660f6f2 · "'recipient addresses are affected only for accounts whose notification says processing data'"
  'says processing data' does not tell the reader what to look for in the notification e-mail. The notice's label is 'Auftragsverarbeitungs-Daten' (data processed on the customer's behalf): name it with that gloss.

### Verdict

NEEDS_FIXES (truth: 5, editorial: 3, advisory: 6)

Coverage: no missed angle found (shard s5 reads its three entries only; whole-run checks belong to s1)
Claims: 34 in scope, 34 with a verdict row (F3 3, F4 2, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: modality
  entry: 2026-12-25/cleverreach-data-theft-dkim-keys-and-api-tokens
  claim_id: "7f651c9cd6"
  url_or_quote: "title: 'CleverReach data theft: intruders exploited an unknown flaw and reached customer data, DKIM keys and API tokens'"
  summary: "The only cited page never says data was stolen, copied or exfiltrated. It says the intruders briefly gained access ('kurzfristig Zugriff ... verschafft'), that this access affected personal data, and informs 'vorsorglich über etwaige Zugriffe auf diese Daten' (as a precaution, about possible access). Fix: 'CleverReach breach: ...' or 'CleverReach intrusion: ...' in the title, and drop 'data theft' from the new registry record's name too (coverage_lookup shows 'CleverReach data theft')."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  claim_id: "c7d2547ad1"
  url_or_quote: "headline: 'check Debian testing, unstable and Ubuntu 26.10 hosts'"
  summary: "None of the six cited pages says Debian testing is affected (the Debian news item covers the unstable upload only; Apiiro names 'Raspbian testing'). The fact is true: https://tracker.debian.org/pkg/anacron (read in this pass) lists 'testing: 2.3-53' and a pending '2.3-53 to 2.3-53.1' migration. Fix: add that page to sources[] and state it in the body."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  claim_id: "34c70ae7d0"
  url_or_quote: "summary: 'Ubuntu 26.10 installs it by default ... No use has been reported.'"
  summary: "Apiiro (oss-sec 1324) says 'The Ubuntu 26.10 desktop manifest and the 27.04 daily desktop manifest both list anacron 2.3-50ubuntu1, so it is installed by default there': the summary drops 'desktop' and widens it to every 26.10 install. Also 'No use has been reported' is on no cited page and nowhere in the body. Fix: 'Ubuntu 26.10 desktop installs it by default'; drop the last sentence or reword it as what the cited posts say (the payload is unknown)."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  claim_id: "2ef1e5921d"
  url_or_quote: "**Exposure:** 'Hosts and images with anacron 2.3-46 through 2.3-53, including Ubuntu 26.10 ... (oss-security 1324)'"
  summary: "The cited post (1324) does not contain '2.3-46' or the range (grep of extract and raw page: 0 hits); it names only 2.3-53 and 2.3-50ubuntu1. The range is on https://seclists.org/oss-sec/2026/q4/1312 ('affecting versions 2.3-46 through 2.3-53'). Fix: cite 1312 for the range and 1324 for the desktop default."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  claim_id: "10dd6f9c89"
  url_or_quote: "**Detection:** 'After a match anacron appends mail headers and output to the trigger file'"
  summary: "The cited post says anacron 'appends mail headers, a Message-ID line with the base64 hash, and the payload text' and that 'If the payload prints anything, the output overwrites the start of the file, so hashing the first 4096 bytes can fail too'. Output is not appended, and the warning a detection engineer needs is lost. Fix: say the headers, Message-ID line and payload text are appended, and payload output overwrites the start, so hashing the first 4 KB can miss it."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  url_or_quote: "'Exploiting it needs a user able to create that file, and the CNA record scores it 7.0'"
  summary: "The same cited EUVD/CNA text gives the mitigating factor that decides how urgent this is, and the entry drops it everywhere: 'the content that matches the specific hash may realistically only be known by the backdoor's author'. A reader now takes any local user to be able to fire it. Fix: add that sentence, attributed to the CNA record, to the body (and a short form to the summary)."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  url_or_quote: "title 'backdoor in Debian and Ubuntu packages'; Exposure and summary name no Debian release"
  summary: "The entry never says whether Debian stable is affected, the first question of anyone running Debian servers. https://tracker.debian.org/pkg/anacron (read in this pass) lists 'o-o-stable: 2.3-30 oldstable: 2.3-36 stable: 2.3-43 testing: 2.3-53 unstable: 2.3-53.1': all three stable releases are below the 2.3-46 range, and testing still held 2.3-53 on 25 December (the fix had not migrated). Fix: state both in Exposure and summary, citing that page."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  url_or_quote: "sourcing_note: 'What the backdoor's payload does is unknown, because only its hash is embedded.'"
  summary: "This is a content statement the body already carries, not provenance. Replace with two sentences on the sourcing: Google's disclosure on oss-security, Debian Security's revert, Apiiro's binary test and Chainguard's Ubuntu status."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  url_or_quote: "references: ['2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root']"
  summary: "The referenced entry is a Linux NFS server kernel heap overflow; it shares only the Debian and Ubuntu product entities with this backdoor and nothing cited relates them. Remove the reference."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  url_or_quote: "'look in the temporary directory for a file of its that has grown past 4 KB'; techniques [T1195.002, T1554, T1053]"
  summary: "'a file of its' is unclear and the check is not executable as written: name anacron's temporary-file pattern (/tmp/anacron-*, on posts 1312 and 1324; a naming pattern of the program, not an indicator). The body also says the backdoor 'keeps the job out of the logs' with no technique id for it (T1564 Hide Artifacts)."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  url_or_quote: "**Detection:** 'hunt for commands spawned by the web-server processes of AWV and the MiCollab Client Service'"
  summary: "The update reports attempts against CVE-2026-155121 in NuPoint Unified Messaging, but the Detection and Exposure lines still name only AWV/conferencing and the Client Service, so a responder following them does not look at the component now being probed. Add NuPoint to both. Previdian's page (cached) also lists an unverified PoC described as 'NuPoint DWR sleep PoC (RecordingUtils.installRecordingFile)', a possible web-log pivot if labelled unverified."
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: "570ddc8ad6"
  url_or_quote: "record 2026-12-25T04:29:12Z summary: '...; treat internet-facing MiCollab as targeted for it too.'"
  summary: "The record summary states more than its section (advice the section does not give) and less (it omits the unverified public PoC that the same record added to cves[] as poc-public). Make it match the section."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  url_or_quote: "section: 'first on 24 December ... ([Previdian, 2026-12-18])'; sourcing_note: 'Mitel is the vendor and the exploitation statement is its own'"
  summary: "The citation is dated six days before the observations it carries: name the page state in the prose ('Previdian's page, updated 25 December, ...'). The sourcing_note could also say that the attempts on CVE-2026-155121 rest on Previdian's sensors alone."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/cleverreach-data-theft-dkim-keys-and-api-tokens
  claim_id: "e53660f6f2"
  url_or_quote: "'recipient addresses are affected only for accounts whose notification says processing data'"
  summary: "'says processing data' does not tell the reader what to look for in the notification e-mail. The notice's label is 'Auftragsverarbeitungs-Daten' (data processed on the customer's behalf): name it with that gloss."
```

## Retro

Scope and cached bodies were enough for almost every claim; the pages are small and read whole.
The one outside read that changed findings was the Debian package page (suite versions), which no cited source carried.
A composer step that reads tracker.debian.org/pkg/<source> for any distro-package entry would settle the stable/testing question before verification.
