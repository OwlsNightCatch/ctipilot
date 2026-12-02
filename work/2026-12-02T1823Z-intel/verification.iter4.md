**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T19:47:20Z · ended_at=2026-12-02T19:59:04Z · duration_seconds=704

## Verification report: 2026-12-02T1823Z-intel (iter4, role post-fix)

### Deltas

- Zimbra tracker hedges in cves[].affected: CVE-2026-50054 'earliest affected release unknown' confirmed on the per-CVE tracker page; the three forgeries' 'complete range unknown' and the precondition strings confirmed on the per-CVE pages (93627, 93628, 93629). The Exposure sentence that repeats the hedge still cites the tracker root, which does not carry it (finding #3). The first-two-forgeries precondition sentence is incomplete for CVE-2026-93628 (finding #4).
- vBulletin: sibling CVEs (CVE-2026-137328 and CVE-2026-137329, 'Patched 19 Nov', four redacted) confirmed against the write-up table; the shortened vendor-note sentence confirmed ('search and private messaging APIs that could expose extraneous user information', Thu 19 Nov '26, three Patch Level 1 builds). The sourcing note's 'prints no date' clause is false (finding #2).
- Mitel: revision statement dated 2026-12-02 and cited to Mitel's advisory (page read fresh today: Revision 2.0, Last Updated 2026-11-24) confirmed; 'directs customers without access to the article to an authorised partner' confirmed ('please contact your Mitel Authorized Partner'); 'through the five flaws' matches CERT-FR's 'ces vulnérabilités'; the two file names stay by decision (finding #6, advisory only). The sourcing_note clause on CERT-FR's date is false (finding #1).
- nginx2root: section and record summary now say Zimbra's row lists neither CVE-2026-121810 (HTTP/3) nor CVE-2026-123634 (resolver); confirmed against the fresh Zimbra 10.1.22 page (row: 123007, 123633, 113425, 118899, 97629) and the entry's own list of five. nginx.org lists CVE-2026-97629 as 'Session forgery when using TLS session tickets', not vulnerable 1.31.7+ and 1.30.6+. No defect.

### F3. Citation does not support the claim

#1. 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, Exposure: "the calendar forgeries as affecting 10.1.16 and 10.1.21 through 10.1.22 with the complete range unknown ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker))". The cited root page says only 'Affected versions: 10.1.16 and 10.1.21–10.1.22' and has no 'complete range unknown'. The hedge sits on https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md (and -93628, -93629): 'ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown'. Add those pages to sources[] and cite them for the hedge.

#2. 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, body: "The first two need an existing meeting's UID, organizer and sequence". Rapid7's table row for CVE-2026-93628 reads 'Existing UID, organizer, attendee and current sequence' and the following sentence names 'UID, organizer, sequence and attendee addresses needed by the first two attacks'. The entry's own cves[] row for CVE-2026-93628 carries the attendee. Add the attendee address for the RSVP forgery.

### F4. Unsupported / hallucinated facts

#3. 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, sourcing_note: "its page prints no date, so 2026-12-02 is the initial-version date of its JSON record." The CERT-FR alert page prints 'Date de la première version 02 décembre 2026', 'Date de la dernière version 02 décembre 2026' and a version table '02 décembre 2026 | Version initiale' (cached HTML body, the extract dropped the table). The date 2026-12-02 is right, the statement about the page is false. Replace with the page's own printed date.

#4. 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request, sourcing_note: "The write-up prints no date, so its citations carry 2026-12-02". The write-up's sidebar Timeline prints '1 Dec 2026 Public disclosure' (after '19 Nov 2026 Security patch released', '24 Nov 2026 CVE IDs requested from VulnCheck', '26 Nov 2026 CVE-2026-137330 reserved') and the footer 'Last updated: 1 December 2026' (cached HTML body, the extract dropped both). The note is false and every '[Duarte Santos, 2026-12-02]' label, sources[0].date and event_date sit one day after the page's own date. Rewrite the note and relabel to 2026-12-01 (VulnCheck and EUVD still date the CVE record 2 Dec 2026).

### F11. Editorial / less-is-more flags (advisory)

#5. (low confidence) 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, body: "APEX does not say which of the five flaws were used". The APEX page gives no ids for the first victim but describes 'bypassed AWV authentication, uploaded files, and achieved command execution through a web shell' and 'the actor sent its authentication-bypass request', which match two of the five flaw classes. The 'cannot determine which vulnerability' sentence concerns the second victim only. Soften to 'does not tie its steps to Mitel's ids' (the sourcing_note's 'does not map them to individual flaws' likewise).

#6. 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection: 'files named lsass.dmp and sec.hiv' appear in Detection, the 2026-12-02 section, the record summary and actions[0]. Style rule 18 counts file-name indicators as IOCs. They are generic artefact names, the attacker-unique names are left out, and the main agent declined this once; recorded as advisory only.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 2)

Coverage: no missed angle found (KEV has no 2026-12-01 or 2026-12-02 additions, matching the run record; a search for BACS or NCSC warnings of 2 December 2026 surfaced nothing newer than the Java4Shell topic of 18 November).

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 666e0bee71
  url_or_quote: "CERT-FR's alert of 2026-12-02 ... its page prints no date, so 2026-12-02 is the initial-version date of its JSON record."
  summary: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/ prints its dates in the document-management table (cached HTML body bfd50a168a4031ed.html.txt lines 214-230 and 376-390): 'Date de la première version 02 décembre 2026', 'Date de la dernière version 02 décembre 2026' and a version table '02 décembre 2026 | Version initiale'. The sourcing_note statement that the page prints no date is false (the extract transport dropped the table); the 2026-12-02 date itself is right. Replace the clause with 'its page prints 2 December 2026 as the date of its first and last version'."
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: bac07ac46d
  url_or_quote: "The write-up prints no date, so its citations carry 2026-12-02, the date VulnCheck's advisory and the ENISA EUVD record give for the CVE."
  summary: "https://duartecsantos.github.io/posts/vbulletin2shell/ prints dates in its sidebar and footer (cached HTML body bf51444cdcb89616.html.txt lines 548-552 and 581): Timeline '13 Nov 2026 Reported privately to vBulletin', '19 Nov 2026 Security patch released', '24 Nov 2026 CVE IDs requested from VulnCheck', '26 Nov 2026 CVE-2026-137330 reserved', '1 Dec 2026 Public disclosure', and 'Last updated: 1 December 2026' (the extract transport dropped them). The note is false, and the page's own date is 2026-12-01, so every '[Duarte Santos, 2026-12-02]' label, sources[0].date and event_date sit one day after the date the page prints. Rewrite the note (the write-up dates its public disclosure 1 Dec 2026, VulnCheck and EUVD date the CVE record 2 Dec 2026) and relabel the Duarte Santos citations and sources[0].date to 2026-12-01 (event_date at the editor's choice)."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 39c594b89d
  url_or_quote: "the calendar forgeries as affecting 10.1.16 and 10.1.21 through 10.1.22 with the complete range unknown ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker))"
  summary: "The cited tracker root page lists the three forgeries only as 'Affected versions: 10.1.16 and 10.1.21–10.1.22' (rows CVE-2026-93627/93628/93629, fresh read 2026-12-02) and nowhere says 'complete range unknown' (grep for unknown, complete range and introduced finds nothing on the page). The hedge is on the per-CVE pages, which the entry does not cite: https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md (and -93628, -93629) say 'ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown'. Add the three per-CVE pages to sources[] and cite them for the hedge in this sentence (the cves[].affected strings that carry the same hedge should point to them too)."
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: e486419f7b
  url_or_quote: "The first two need an existing meeting's UID, organizer and sequence, which an event shared with the attacker exposes"
  summary: "Rapid7's table (https://www.rapid7.com/blog/post/ve-calendar-forgery-and-stored-xss-in-zimbra-part-2) gives 'Existing UID, organizer and current sequence' for CVE-2026-93627 but 'Existing UID, organizer, attendee and current sequence' for CVE-2026-93628, and the sentence after it reads 'the legitimate invitation already exposes the UID, organizer, sequence and attendee addresses needed by the first two attacks'. The entry's own cves[] row for CVE-2026-93628 lists the attendee, so the body understates the second flaw's precondition. Say 'UID, organizer and sequence, and for the RSVP forgery the attendee address'."
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 00917b9240
  url_or_quote: "APEX does not say which of the five flaws were used"
  summary: "(low confidence) The APEX page does not give MTLVULN or CVE ids for the first victim, but it describes the steps by flaw class: 'the threat actor fingerprinted the MiCollab version, bypassed AWV authentication, uploaded files, and achieved command execution through a web shell' and (page lead) 'the same second that the actor sent its authentication-bypass request'. Those match the authentication-bypass and arbitrary-file-upload flaws, so 'does not say which' is stronger than the page. The 'cannot determine which vulnerability' sentence is about the second victim only. Consider 'does not tie its steps to Mitel's ids, though it describes an authentication bypass, file uploads and command execution at the first victim'; the sourcing_note's 'does not map them to individual flaws' wants the same softening."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 607c2a9bbe
  url_or_quote: "files named lsass.dmp and sec.hiv in the temp directory"
  summary: "Style rule 18 lists file-name indicators among the zero-IOC items. The entry names two CERT-FR file names in Detection, the 2026-12-02 section, the record summary and actions[0] ('among them lsass.dmp and sec.hiv'). The names are generic credential-dump artefacts (the main agent declined this once, remediation line 9), the attacker-unique names (i.exe, agent.bat, m8.bat, c.bat, o.txt) are correctly left out, and F11 never blocks; flagged so the decision is on record."
```

## Retro

- The two worst defects (findings #3 and #4) are claims of absence about a cited page ('prints no date') that the extract transport cannot answer: the cached `.html.txt` carried the dates the extract dropped. A scope row or tag for absence statements in `sourcing_note` that points at the `.html.txt` body would have found them on the first pass.
- The scope's `bodies:` block lists only the `.extract.txt` paths; naming the `.html.txt` sibling beside each would save a directory listing per page.
