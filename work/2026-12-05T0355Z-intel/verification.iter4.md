**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-05T05:36:57Z · ended_at=2026-12-05T05:42:39Z · duration_seconds=342

## Verification report: 2026-12-05T0355Z-intel (iter4, role fix-check)

### Deltas

- 1. Zimbra CERT-FR clause: confirmed fixed. The page's Documentation block references CVE-2026-113425, 118899, 123007, 123633, 66911, 66912, 93641, 93642, 93643, 93647 and 97629 and none of the 23 further ids (137834 to 137857 minus 137843); 'versions antérieures à 10.1.22' is printed.
- 2. Zimbra sourcing_note date clause: confirmed fixed. Rapid7 JSON-LD datePublished 2026-11-30, dateModified 2026-12-02; the disclosure timeline gives 'December 2, 2026: This disclosure blog'.
- 3. Zimbra record summary in reader terms: confirmed fixed. No composition language remains; the 137848 sentence matches the last body paragraph and the tracker page (delegated administrator with archive-management authority, port 7071).
- 4. 'As of 2026-12-05' on the unfixed counts: confirmed fixed and the counts recompute from the raw README: 21 of the 23 further ids (all but 137847 fixed in 10.1.21 and 137853 restricted) plus 5 of the original nine (93627, 93628, 93629, 93648, 137843) = 26 of 32; 44 'No confirmed fix' rows in the index (43 CVE ids plus ZIMBRA-FAKESHAREOWNERXSS), 44 - 26 = 18 outside the 32.
- 5. Zimbra T1136.001: confirmed applied; resolves active (Local Account); the tracker row says 'Create a chosen-password global administrator'.
- 6. Confluence BSI revision date: the CSAF revision_history (fresh read) lists revision 2 at 2026-11-16T23:00:00.000+00:00, 'Exploit aufgenommen', so the clause and the CSAF URL are right to the literal; one advisory remark on the Berlin-versus-UTC convention (see findings).
- 7. Confluence Detection no longer names the XML-RPC endpoint: confirmed; the line now names the soap-axis1 servlet path and JVM child processes, both in Rapid7's account.
- 8. Confluence action scoped to 9.x or earlier: confirmed; Atlassian says the feature was fully removed in 10.0 and the action keeps 'no restart' and the 403 check from the advisory.
- 9. Confluence techniques T1059.004, T1552.001, T1558.004, T1078.004: confirmed; each maps to a behavior Rapid7 describes (Bash/curl, credential-named attachments, GetNPUsers AS-REP roast, M365 legacy-auth sign-in as a service account) and all resolve active; 'techniques' is in the record's fields.
- 10. Confluence sourcing_note: confirmed fixed. Rapid7 carries the 2026-11-17 module date and relays N-able's 2026-11-13 report; Huntback's 21 nc_ rigs come from a public pool page; BleepingComputer relays Previdian's honeypot; the CISA 2026-11-18 page lists only 'Apache Axis Unsafe Reflection Vulnerability' with no actor.
- 11. CODESYS sourcing_note: confirmed fixed. CSIRT Italia, Limes and Ostorlab each print the 9.8 score, CERT@VDE's page carries 9.8, EUVD-2026-138145 shows CVSS 4.0 9.3 with assigner CERTVDE, and the ACN alert gives no PoC location.
- 12. Ping body hedge: confirmed fixed. 'could let a user obtain elevated privileges or gain unauthorized control over the application' matches EUVD-2026-141867 ('This could allow a user to obtain elevated privileges or gain unauthorized control over the application').
- 13. Infomaniak Exposure line: confirmed fixed. French Breaches prints 'institutions publiques, notamment en France, en Suisse et en Belgique' and the entry cites that page.
- 14. Infomaniak sourcing_note: confirmed fixed and accurate. Both outlets give 4 December as the detection and notification day (Fuites Infos: 'ne date pas l'intrusion'); French Breaches' box 'Date de l'incident 04/12/2026' is the day of detection in its body, and its data-field list is hedged as 'hypothétiques'.

### F11 Editorial / less-is-more flags

#1 · 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce · claim 1e7d909986 · "its second revision of 2026-11-16 notes that an exploit was added (translated from German)"
  (low confidence) Mixed time-zone convention for the two BSI dates. The CSAF (https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4427.json, fresh read) prints revision 2 as "2026-11-16T23:00:00.000+00:00" (generator date 2026-11-17T10:42:04Z), which is 17 November at midnight Berlin time, while the same entry labels the citation and sources[] date of the page 2026-11-10 for revision 1, "2026-11-09T23:00:00.000+00:00", i.e. the Berlin date. The literal timestamp supports 2026-11-16 and one day is within time-zone tolerance, so this is advisory: either keep the literal and name the time (2026-11-16T23:00Z) or use 2026-11-17 to match the 2026-11-10 convention.
  class: date

### Verdict

CLEAN

Coverage: fix-check: no whole-run check performed; run record notes checked against the five remediated entries and no fact they state moved
Claims: 27 in scope, 27 with a verdict row (ok 27)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce
  claim_id: 1e7d909986
  url_or_quote: "its second revision of 2026-11-16 notes that an exploit was added (translated from German)"
  summary: "(low confidence) Mixed time-zone convention for the two BSI dates. The CSAF (https://wid.cert-bund.de/.well-known/csaf/white/2026/wid-sec-w-2026-4427.json, fresh read) prints revision 2 as \"2026-11-16T23:00:00.000+00:00\" (generator date 2026-11-17T10:42:04Z), which is 17 November at midnight Berlin time, while the same entry labels the citation and sources[] date of the page 2026-11-10 for revision 1, \"2026-11-09T23:00:00.000+00:00\", i.e. the Berlin date. The literal timestamp supports 2026-11-16 and one day is within time-zone tolerance, so this is advisory: either keep the literal and name the time (2026-11-16T23:00Z) or use 2026-11-17 to match the 2026-11-10 convention."
```

## Retro

The scope's passages for the Zimbra counts could not decide anything: the README extract is a few truncated windows, and the count needed the raw html.txt copy and a script over its table rows.
A one-line pointer in the scope to the raw copy when the extract is a windowed fragment (here the tracker README) would save the first probe call.
