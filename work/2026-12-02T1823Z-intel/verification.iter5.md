**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T20:01:52Z · ended_at=2026-12-02T20:12:25Z · duration_seconds=633

## Verification report: 2026-12-02T1823Z-intel (iter5, role post-fix)

### Deltas

- Mitel sourcing note, CERT-FR first/last version date: confirmed fixed. The cached `.html.txt` of the CERT-FR alert prints "Date de la première version 02 décembre 2026" and "Date de la dernière version 02 décembre 2026". The `.extract.txt` drops the table, as the brief warned.
- Mitel, APEX gives no flaw ids for the steps (body, 2026-11-27 section, sourcing note): confirmed fixed. A fresh read of the APEX page shows Exhibit 1 with no flaw id per step; MTLVULN ids appear only in the background paragraph, and root-escalation details are "not published here".
- vBulletin dates: confirmed fixed. The write-up's html carries "1 Dec 2026 | Public disclosure" and "Last updated: 1 December 2026"; the Duarte Santos labels, sources[0].date and event_date read 2026-12-01. VulnCheck (page `date_2026-12-02`, `date_printed` 2026-12-02) and the EUVD record (EUVD-2026-141666, datePublished "Dec 2, 2026") both date the CVE 2 December. One residual, finding #2 below (the EUVD record is named in the sourcing note but is not a source record).
- Zimbra per-CVE tracker pages: confirmed fixed. Fresh reads of the -93627, -93628 and -93629 tracker pages each give "ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown". The reworded precondition (UID, organizer and sequence, plus the attendee for the RSVP forgery) matches both the tracker pages and the Rapid7 table. The Detection paragraph states only what the Rapid7 page says (RFC From/METHOD/UID/SEQUENCE/ORGANIZER/ATTENDEE, the COUNTER indicator, loginAs and Sieve inventory with the "may not expose" hedge).
- nginx update (Zimbra 10.1.22 row): confirmed. The Zimbra page (fresh) lists the five ids 123007, 123633, 113425, 118899, 97629 in one row and nginx.org lists 97629 as "Session forgery when using TLS session tickets", fixed in 1.31.7 and 1.30.6, while the HTTP/3 (121810) and resolver (123634) flaws are absent from the row. The record summary matches the section, `updated_at` equals the record `at`, and the diff shows only affected_products, entities, sources and body besides the record.

### Truth: citation does not support the claim (F3)

#1 `2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection`, Defender takeaway: "APEX says patching alone will not close an intrusion that started earlier, NCSC-NL adds that updated systems may also have been compromised ([NCSC-NL, 2026-12-01](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json))". The NCSC-NL CSAF page carries "geboden security updates mogelijk niet voldoende" and "systemen die reeds upgedate zijn", not the APEX claim. The APEX page says "APEX Labs assesses patching alone will not close an intrusion that started earlier" (read fresh). The chain ends on the NCSC-NL link. Fix: cite APEX directly after the APEX clause and keep the NCSC-NL link on the NCSC-NL clause.

### Editorial: claims missing inline citation (F5)

#2 `2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request`, sourcing_note: "VulnCheck's advisory and the ENISA EUVD record date the CVE 2 December 2026". sources[] lists the write-up, the vBulletin patch note and VulnCheck only. The fact is true (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-141666, fresh read, datePublished "Dec 2, 2026"). Add it as a corroborating source dated 2026-12-02, or cut the EUVD clause.

### Advisory (low confidence and F11)

#3 (low confidence) `2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection`, 2026-12-02 section: "outbound connections to a raw IP address and to an sslip.io hostname, a hidden file in the appliance's cache directory and, in the Windows temp directory, an executable, three batch scripts, a text file, and files named lsass.dmp and sec.hiv". CERT-FR's "Recherches de compromission" is a bare indicator list ("rechercher ces indicateurs de compromission") and states neither connections nor that the Linux path is on the appliance. The counts do match (i.exe; agent.bat, m8.bat, c.bat; o.txt; lsass.dmp; sec.hiv). Wording without direction and host type would be safer.

#4 (low confidence) same entry, Detection line: "CERT-FR adds connections to a raw IP address, a hidden file in the appliance's cache directory and, on Windows hosts, an executable, batch scripts, and files named lsass.dmp and sec.hiv in the temp directory". Same gap, same fix.

#5 F11 same entry: the file-name indicators lsass.dmp and sec.hiv appear in the Detection line, the 2026-12-02 section, the record summary and actions[0]; the style rule is zero file-name indicators. The earlier decision to keep them is noted. Advisory only.

### Checked and clean

Every other claim in scope holds against the page read this iteration (75 of 75 rows answered; see the claims file). Mitel: five CVSS values and tracking ids, revision 2.0 of 2026-11-24, KB000129195, July advisory fix release 10.3 (10.3.0.18), KEV dateAdded 2026-11-25 for all five, NCSC-NL revision 1.0.1 of 2026-12-01, BSI revision 2 text "Aktive ausnutzung gemeldet" (stamp 2026-11-25T23:00Z, inside the one-day timezone tolerance), the two new and four earlier evidence quotes verbatim (the translated CERT-FR quote's `original:` is a verbatim substring of the page). vBulletin: all write-up claims, the six-more-vulnerabilities table, the vendor patch note of 19 November, VulnCheck scope and score. Zimbra: Rapid7 table, scores, fix releases, 10.1.22 statement, the page's visible dateline "Dec 2, 2026" (JSON-LD datePublished is 2026-11-30, disclosed in the sourcing note), the tracker index ranges for 93641, 93642, 93647, 93648 and 137843, and the CNA score present only for CVE-2026-50054. Run record notes: counts, the KEV-window "no additions" line and the "October flaw CVE-2026-97629" statement (store entry 2026-10-20) hold; `completed` (19:02:06Z) precedes the nginx update `at` (19:15:56Z), which is operator-record chronology only. No org-triage, watchlist or workflow vocabulary, no em dash in reader-facing text, classification present on all entries.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 3)

Coverage: no missed angle found (the run record's KEV window is empty, the borderline-drop list names its reopen conditions, and no further in-window critical/high item surfaced from the dedup lookups).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: fe54b7f818
  url_or_quote: "APEX says patching alone will not close an intrusion that started earlier, NCSC-NL adds that updated systems may also have been compromised ([NCSC-NL, 2026-12-01](https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json))"
  summary: "The NCSC-NL CSAF page does not carry the APEX statement; the sentence chains an APEX claim and an NCSC-NL claim and ends the chain on the NCSC-NL link. The words are on the APEX page only ('APEX Labs assesses patching alone will not close an intrusion that started earlier', verified fresh) while the NCSC-NL page says 'geboden security updates mogelijk niet voldoende' and 'systemen die reeds upgedate zijn'. Put the APEX citation directly after the APEX clause and keep the NCSC-NL link on the NCSC-NL clause."
- code: F5
  category: missing-citation
  class: date
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 94bf2feb48
  url_or_quote: "VulnCheck's advisory and the ENISA EUVD record date the CVE 2 December 2026"
  summary: "The EUVD record is named in the sourcing note but sources[] holds only the write-up, the vBulletin patch note and VulnCheck, so a reader cannot check that date claim. The fact is true (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-141666, read fresh this iteration, datePublished 'Dec 2, 2026'). Add that URL as a corroborating source dated 2026-12-02, or cut the EUVD clause."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 93080b3dab
  url_or_quote: "outbound connections to a raw IP address and to an sslip.io hostname, a hidden file in the appliance's cache directory and, in the Windows temp directory, an executable, three batch scripts, a text file, and files named lsass.dmp and sec.hiv"
  summary: "(low confidence) CERT-FR's 'Recherches de compromission' section is a bare indicator list (an IP, an sslip.io host, two URLs, /var/lib/.cache/.sysd, two hashes, seven C:\\Windows\\Temp files). It states neither that these are outbound connections nor that the Linux path is on the appliance; the counts (one executable, three batch scripts, one text file, lsass.dmp, sec.hiv) do match. Consider 'indicators' and 'a hidden file under /var/lib' wording without the direction and host type."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 607c2a9bbe
  url_or_quote: "CERT-FR adds connections to a raw IP address, a hidden file in the appliance's cache directory and, on Windows hosts, an executable, batch scripts, and files named lsass.dmp and sec.hiv in the temp directory"
  summary: "(low confidence) Same gap as the Update section sentence: the CERT-FR page lists indicators to search for and does not say 'connections' or 'appliance'. Same fix."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  url_or_quote: "files named lsass.dmp and sec.hiv in the temp directory"
  summary: "File-name indicators from CERT-FR's IOC list sit in the Detection line, the 2026-12-02 section, the record summary and actions[0]; the style rule is zero file-name indicators. The earlier decision to keep them (generic artefact names) is noted, advisory only."
```

## Retro

- The cached `.extract.txt` of the CERT-FR page drops the version table, so the date check needed a second grep in `.html.txt`; the scope note could name "check .html.txt" per claim tagged `date` for that host.
- The vendor forum cached body (vBulletin) is mostly navigation and cost a large read; a bodies line with the dateline offset would save it.
- A tracker for whether a sourcing-note-only source (EUVD here) has a sources[] record would catch the F5 class earlier.
