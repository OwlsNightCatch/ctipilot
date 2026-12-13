**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T18:04:33Z · ended_at=2026-12-13T18:43:47Z · duration_seconds=2354

## Verification report: 2026-12-13T1406Z-audit (iter4, role post-fix)

### Deltas

- 1 (Lazarus KEV feed): confirmed fixed. KEV catalogue 2026.12.11 lists CVE-2025-49113 with dateAdded 2026-02-20 and title 'RoundCube Webmail Deserialization of Untrusted Data Vulnerability'; the entry cites the feed with that date and quotes the title.
- 2 (Lazarus record summary): confirmed fixed, the record's KEV statement now rests on the cited feed.
- 3 (Gunra CVE-2024-55591 KEV feed): confirmed fixed. Feed dateAdded 2025-01-14 and 2025-03-18 for CVE-2025-24472; the entry cites the feed (dated 2025-03-18) with the shared listing title as evidence.
- 4 (Adobe Commerce uncited host-artefact sentence): confirmed removed from the detection paragraph; no residual claim about what a takeover leaves.
- 5 (Adobe Commerce correction section): confirmed fixed, the section and the record summary state only that the analysis no longer claims a takeover leaves no file to find.
- 6 (Rapid7 sourcing_note): confirmed fixed. The cached Rapid7 post reproduces the operator README lines 'Microsoft patch from June 2025 MUST NOT be installed' and 'If patched, exploit fails', so 'mentions the June 2025 patch only through the operator's README' is right.
- 7 (Rapid7 record summary): confirmed fixed, same wording as the sourcing_note.
- 8 (CitrixBleed 2 record summary): confirmed fixed; the two restating actions (gpupdate/AppMgmt, ns.log hunt) and two standing-practice actions are named as such.
- 9 (Xerox 11-08 'now also warns'): confirmed removed; the 11-05 section carries the warning, checked against the v6 advisory PDF.
- 10 (TYPO3 record states the title change): confirmed. All ten advisories SA-025..SA-034 read: SA-027 Critical, SA-026 High, CVSS 4.0 vectors only, so cvss null is right; SA-029 'known to be actively exploited'.
- 11 (NemesIIS record grammar): the dropped word is restored ('45 of the 65 bodies are cities, counties and towns', Infrawatch table 45 of 65); the sentence is a mild comma splice, not filed.
- 12 (Danfoss title): confirmed, 'France, Switzerland and at least six more countries' matches BleepingComputer's 'at least six more countries'.
- 13 (audit report Magnolia row): confirmed, the 6.4.12 release notes say 'Magnolia 6.4.11-sp1 introduced this change, and 6.4.12 includes it', matching the row text.
- 14 (KEV recount): confirmed on disk. 21 entries gained cisa-kev in cves[].status against the pre-fire base (24 CVE additions, 22 distinct CVEs), every one now cites the CISA feed, and macOS Screen Sharing is the one that already did, so 20 of 21 holds in the report (sections 3 and 5), the run record and prompts/CHANGELOG.md.
- 15 (run record completed/duration): confirmed consistent. completed 2026-12-13T16:17:45Z with 7879 s from started 14:06:26Z, publish_status pending; publish_run.py close runs run_record.py restamp, which rewrites both.
- 16 (ExtendThemes event_date 2026-12-05): confirmed. Wordfence says the vendor feed 'began serving a malicious notice on December 5 at 20:25 UTC'; the kubiobuilder notice gives December 5 20:25 UTC to December 7 14:18 UTC.
- 17 (Bedag summary): confirmed. The 12 December 12:00 status carries 'seit Freitag, 11. Dezember 2026, 9:30 Uhr keine kritischen Aktivitaeten'; the 13 December 14:00 status stands on its own words.
- 18 (Gunra CVE-2024-55591 feed): confirmed fixed, as 3.
- 19 (Gunra CVE-2025-24472 feed): confirmed fixed, as 3.
- 20 (nginx CHANGES labels): confirmed. CHANGES prints 'Changes with nginx 1.31.11 09 Dec 2026', CHANGES-1.30 'Changes with nginx 1.30.9 09 Dec 2026'; the 2026-12-09 sources[] records stand.
- 21 (NGINX Plus release notes label): confirmed. PLS.37.3.2.1 (CR) and PLS.37.0.10.1 (LTS) are dated December 09, 2026 and list CVE-2026-137663, 141128, 141132, 141133, 141135, 141138.
- 22 (Synology DSM 6.2): confirmed on a fresh read. Revision 6 of 2026-12-09 'Update fix status for DSM 6.2'; row 'DSM 6.2 | Critical | Upgrade to 6.2.4-25556-9 or above'; DSM Enterprise 1.0 OnGoing; mitigation 'Disable HTTP/2 under Control Panel > Network > Connectivity'.

### F3 Citation does not support the claim

#1 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim 6be755c3df · "watchTowr's Attacker Eye honeypot network has recorded real-world exploitation since 1 September"
  frontmatter immediate_action dates the start of exploitation to 1 September. SecurityWeek (2026-09-01) says only 'WatchTowr reported on Tuesday that it has already seen in-the-wild exploitation ... with attackers minting themselves admin tokens'; The Hacker News says 'merely days after public disclosure'; the Wiz post gives no start date. 1 September is the day watchTowr reported it, not a stated start. Reword to 'reported on 1 September' or 'observed by 1 September'.
  class: date

#2 · 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated · claim a95bdab214 · "Previdian's honeypot caught a .NET deserialization attempt against an ITSM decoy on 2026-12-09"
  summary puts the capture on 2026-12-09. The Previdian post (https://blog.previdian.com/ivanti-itsm-exploitation-attempts/) is dated '9 December 2026 | Ryan Dewhurst' and says 'has captured' with no capture date; SecurityWeek says 'Previdian on Wednesday reported seeing an exploitation attempt'. 2026-12-09 is the report date, not the capture date (the body is right: 'reported on 2026-12-09 that its honeypot network captured'). Reword the summary to 'reported on 2026-12-09 that its honeypot had caught', and the headline's 'a honeypot saw an ITSM exploit attempt a day later' (same date) to a wording that does not date the capture.
  class: date

### F11 Editorial / less-is-more flags

#4 · 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited · "then any child of that shell other than snmptrap — Elastic advises hunting retroactively with it"
  em dash in the Detection line, text this fire's internal trim wrote (HEAD carries no such sentence; the added line contains the dash). Replace with a comma or a full stop.

#5 · docs/audits/2026-12-13-quality-audit.md · "## 7. Fixes shipped in this commit"
  section 7 lists every changed tool, prompt and state file but not the two documentation edits in the same commit: CLAUDE.md (the entry_record.py row now says kev-tag cites CISA's catalogue feed) and docs/architecture.md (the kev-tag paragraph, tagged v4.121). Add them to the list or fold them into the entry_record.py bullet.

### F14 Quantifier without source

#3 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim b853884dc9 · "it puts the worker's process lineage first, since a standard worker runs no external programs, and says success is hard to judge from application logs alone"
  (low confidence) AhnLab (https://asec.ahnlab.com/en/96989/) carries 'Since it is difficult to determine whether an attack was successful based on application logs alone, process traces and kernel logs must be collected and analyzed together' only in the mail-proxy CVE-2026-113425 section; the entry's clause reads as covering all five flaws. Scope the sentence to that flaw, or cite where the page states it for all five.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 3)

Coverage: no missed angle found. Searches on December 2026 exploited flaws, Swiss municipal and cantonal incidents and December Patch Tuesday returned only items the store or the run record already carries: Exchange CVE-2026-145693, Azure API Management CVE-2026-139934 (2026-11-24 entry), Bedag and Abacus (Bedag update, Abacus watch item), and BACS's twelve AI-agent reports (2026-11-25 entry, recovered by the 2026-12-06 audit).
Claims: 207 in scope, 207 with a verdict row (F14 1, F3 2, ok 204)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  claim_id: 6be755c3df
  url_or_quote: "watchTowr's Attacker Eye honeypot network has recorded real-world exploitation since 1 September"
  summary: "frontmatter immediate_action dates the start of exploitation to 1 September. SecurityWeek (2026-09-01) says only 'WatchTowr reported on Tuesday that it has already seen in-the-wild exploitation ... with attackers minting themselves admin tokens'; The Hacker News says 'merely days after public disclosure'; the Wiz post gives no start date. 1 September is the day watchTowr reported it, not a stated start. Reword to 'reported on 1 September' or 'observed by 1 September'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated
  claim_id: a95bdab214
  url_or_quote: "Previdian's honeypot caught a .NET deserialization attempt against an ITSM decoy on 2026-12-09"
  summary: "summary puts the capture on 2026-12-09. The Previdian post (https://blog.previdian.com/ivanti-itsm-exploitation-attempts/) is dated '9 December 2026 | Ryan Dewhurst' and says 'has captured' with no capture date; SecurityWeek says 'Previdian on Wednesday reported seeing an exploitation attempt'. 2026-12-09 is the report date, not the capture date (the body is right: 'reported on 2026-12-09 that its honeypot network captured'). Reword the summary to 'reported on 2026-12-09 that its honeypot had caught', and the headline's 'a honeypot saw an ITSM exploit attempt a day later' (same date) to a wording that does not date the capture."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: b853884dc9
  url_or_quote: "it puts the worker's process lineage first, since a standard worker runs no external programs, and says success is hard to judge from application logs alone"
  summary: "(low confidence) AhnLab (https://asec.ahnlab.com/en/96989/) carries 'Since it is difficult to determine whether an attack was successful based on application logs alone, process traces and kernel logs must be collected and analyzed together' only in the mail-proxy CVE-2026-113425 section; the entry's clause reads as covering all five flaws. Scope the sentence to that flaw, or cite where the page states it for all five."
- code: F11
  category: editorial-advisory
  entry: 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited
  url_or_quote: "then any child of that shell other than snmptrap — Elastic advises hunting retroactively with it"
  summary: "em dash in the Detection line, text this fire's internal trim wrote (HEAD carries no such sentence; the added line contains the dash). Replace with a comma or a full stop."
- code: F11
  category: editorial-advisory
  entry: docs/audits/2026-12-13-quality-audit.md
  url_or_quote: "## 7. Fixes shipped in this commit"
  summary: "section 7 lists every changed tool, prompt and state file but not the two documentation edits in the same commit: CLAUDE.md (the entry_record.py row now says kev-tag cites CISA's catalogue feed) and docs/architecture.md (the kev-tag paragraph, tagged v4.121). Add them to the list or fold them into the entry_record.py bullet."
```

## Retro

The claim ledger's passages were pointers only; entries whose product tables sit in client-rendered pages (Ivanti per-product advisories, the NCSC-CH hub) could not be read from the cached extract, so the primary check fell back on secondary reporting. A cached API read for hub posts is now in place; the same for Ivanti's advisory hub would remove the gap.
fetch_source.py --grep treats -i as part of the pattern; a documented case-insensitive flag or inline (?i) support would save a retry per page.
Counting claims in the audit report (cache page counts, watched-URL counts) cannot be reproduced after the fire changes the store; the report should name the command and the state it measured, or the facts line should carry them.
