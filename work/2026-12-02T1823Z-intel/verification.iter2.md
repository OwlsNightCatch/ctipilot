**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T19:17:04Z · ended_at=2026-12-02T19:28:50Z · duration_seconds=706

## Verification report: 2026-12-02T1823Z-intel (iter2, role post-fix)

### Deltas

- Mitel APEX date note and summary hedge (iter1 F3): confirmed fixed. Mitel's page says "the risk may be mitigated by restricting external access to the AWV component", the summary now carries it; the APEX page prints only "Published November 2026" and its host header changes at deploy (Last-Modified read today: Tue, 01 Dec 2026 21:17:29 GMT), consistent with the note.
- vBulletin date note and source order (iter1 F3): the date statement holds (VulnCheck advisory metadata date_2026-12-02; EUVD datePublished "Dec 2, 2026"; the write-up prints no date) and the write-up is now the primary. A new problem sits in the same sourcing note (finding #2).
- Zimbra summary modality (iter1 F3): confirmed fixed for the XSS wording (Rapid7: "while the XSS payloads execute when the recipient selects a message or uses its calendar or sharing controls"); one residual phrase, "hijacked session", is finding #7 (low confidence).
- Zimbra ranges, CNA score, delegation prerequisite, Exposure wording (iter1 F8/F9/F14): every range and score in the nine `cves[]` records matches the tracker index (calendar forgeries 10.1.16 and 10.1.21-10.1.22, the three 10.1.21 fixes "Before 10.1.21", Scheduler XSS and GrantPermission bypass 10.1.0-10.1.22) and the CVE-2026-50054 page (8.1 Rapid7, 7.1 CNA, 10.1.16-10.1.19, fixed 10.1.20). The prerequisite sentence matches Rapid7 ("The grant request must run with authority over the victim's account"). One new adjacency defect on the CVE-2026-137843 clause (finding #1).
- vBulletin detection scope (iter1 F8): the access-log versus WAF-log statement now follows the proof of concept (payload in `--data`, route in the URL path). One derived host-signal sentence is finding #9 (low confidence).
- F10 update on nginx2root: the update-versus-new decision holds (Zimbra's 10.1.22 row is a downstream fix of the same finding, `updated_at` and the section `at` both 2026-12-02T19:15:56Z, fields affected_products, body, entities, sources match the diff), but the section repeats a Zimbra label that nginx.org contradicts for one id (finding #5).

### F3 Citation does not support the claim

#1 `2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws`, claim dffe5ea84a. Quote: "CVE-2026-137843 (8.1), a bypass through the legacy GrantPermission request, has no public fix ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md))". The cited CVE-2026-50054 page says only "The independently implemented legacy GrantPermission handler has a separate authorization flaw" and "the legacy handler that still reaches the writer"; CVE-2026-137843 appears only inside a link URL, with no score and no "no public fix". Rapid7's post table ("8.1 High", "No public fix listed") and the tracker index ("8.1 High Rapid7", "No confirmed fix") carry both. Fix: split the clause, cite the post or the index for the CVE-2026-137843 half.

### F4 Unsupported / hallucinated facts

#2 `2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request`, sourcing_note, claim 9f45210730. Quote: "The vendor's own patch note could not be read (HTTP 403 on every route)". I read https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2 this iteration through `fetch_source.py extract` (served via the jina rung): "Thu 19 Nov '26, 2:20pm ... Patches Released: vBulletin 6.2.4 Patch Level 1, 6.2.3 Patch Level 1, 6.2.2 Patch Level 1". The statement is false as published and is fetch-transport narration in a reader-facing field. The run record repeats it (fetch_failures entry "walled on every transport", and the Single-source note "the vBulletin vendor note is walled"). Fix: rewrite the sourcing_note from the page (see #4) and correct both run-record lines.

#3 `runs/2026-12-02/2026-12-02T1823Z-intel`, notes. Quote: "Published: vBulletin2Shell CVE-2026-137330 and the Rapid7 Zimbra disclosure as `notable` vulnerability entries, one update record on the Mitel MiCollab entry (CERT-FR alert ALE-018)." The frontmatter has `entries_updated: 2` and `updated_entry_ids` lists the Mitel entry and `2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws` (update record 2026-12-02T19:15:56Z). The notes account for one update record and say nothing of the second. Fix: add the nginx2root record and its ground (Zimbra's 10.1.22 release row) to the Published line.

### F6 Strengthen primary source

#4 `2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request`. The vendor's patch note (URL in #2, read this iteration) is missing from `sources[]`. It is dated "Thu 19 Nov '26", lists the same three Patch Level 1 builds and "If you are using an older version of vBulletin, you should upgrade to vBulletin 6.2.4 Patch Level 1 as soon as possible", and describes the release as fixing "search and private messaging APIs that could expose extraneous user information" with no mention of the RCE or unserialize(). The write-up's own table dates the two other CVEs it lists (CVE-2026-137328, CVE-2026-137329) "Patched 19 Nov". The entry never tells the reader that the builds have been available since 2026-11-19 (a fact that sharpens "install now") or that the vendor's own note does not name this flaw, so the PL1 fix for the RCE rests on the researcher and on VulnCheck's affected ranges. Add the note as a corroborating source with its date, state both facts in the body with that citation, and set the sourcing_note to match.

### F9 Surface contradiction

#5 `2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws`, section 2026-12-02T19:15:56Z and its record summary (claims 916d60aa3f, 870d493b3c). Quote: "list the NGINX2Root patches as the release's one security fix: CVE-2026-123007, CVE-2026-123633, CVE-2026-113425, CVE-2026-118899 and CVE-2026-97629". Zimbra's row reads "Fixed multiple NGINX2Root vulnerabilities in the bundled NGINX proxy component" and lists CVE-2026-97629. nginx.org's advisories page (fetched fresh) lists CVE-2026-97629 as "Session forgery when using TLS session tickets", "Not vulnerable: 1.31.7+, 1.30.6+", among the October fixes, and the store carries it on `2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6`. The entry's own list of the ten November flaws (nginx.org, 1.31.9 and 1.30.7) does not include it. The section relays Zimbra's label for all five ids and says nothing of the mismatch. Fix: add a clause that Zimbra files CVE-2026-97629 in the same row although nginx.org lists it among the 1.30.6 and 1.31.7 fixes, in the section and the record summary.

### F11 Editorial / less-is-more flags (advisory, low confidence)

#6 `2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection`, claim 433568dbf1 (F3 shape, low confidence). Quote: "an executable, three batch scripts, a text file, an LSASS dump file and a registry-hive file". CERT-FR lists only paths (i.exe, agent.bat, m8.bat, c.bat, o.txt, lsass.dmp, sec.hiv) without describing them; the file types are the entry's reading of the names. Same wording in the Detection line (b695f3d8c5), the record summary (feec1e689f) and the action ("credential-dump and staging files CERT-FR lists"). Say "files named lsass.dmp and sec.hiv" or attribute the reading.

#7 `2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection`, claim 9a620413cb (F14 shape, low confidence). Quote: "the patch route through KB000129195, which is available only through a Mitel partner". CERT-FR: "L'obtention de l'accès à la base de connaissance se fait en contactant le partenaire agréé Mitel"; Mitel offers the partner route to those without portal access ("If you do not have access to this link, please contact your Mitel Authorized Partner"), and the entry's own body and sourcing note speak of a customer portal. "Only" is on neither page.

#8 `2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws`, claim c50d01a250 (F3 shape, low confidence). Summary: "once a payload or hijacked session supplies the victim's authority". Rapid7: "The XSS findings provide the victim's authenticated session without revealing their credentials"; tracker: "temporary same-origin script execution supplies that authority". No hijacked session is described, and the body says "through the victim's authenticated session". Align the summary.

#9 `2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request`, claim 392f0c9309 (F8 shape, low confidence). Quote: "the web server or PHP worker spawning a shell, or reading the forum's configuration file, is the matching host signal." The write-up gives the configuration read as post-exploitation capability, not as telemetry, and a PHP application reads its own configuration on every request, so a bare file-read signal does not discriminate. Keep the shell-spawn signal and tie the config read to a spawned child.

### Checked and clean (no finding)

All other 59 claims have `ok` rows. Notable passes: KEV dateAdded 2026-11-25 for all five Mitel CVEs (fresh `cisa-kev`); BSI CSAF revision 2 (2026-11-25T23:00Z) "Aktive ausnutzung gemeldet" and "kritisch"; NCSC-NL 1.0.1 of 2026-12-01 "mogelijk ... systemen die reeds upgedate zijn" and "Momenteel is nog onbekend"; CERT-FR alert prints no date and its JSON record gives "Version initiale" 2026-12-02 (sourcing-note statement holds); the new CERT-FR evidence quote and its `original:` are verbatim substrings; Mitel July advisory MISA-2026-0006 names 10.3 (10.3.0.18) as the fix; the Rapid7 post's disclosure timeline ("December 2, 2026: This disclosure blog") supports the 2026-12-02 date against the JSON-LD datePublished 2026-11-30 the sourcing note discloses; the tracker shows a separate CNA score for CVE-2026-50054 only among the nine; EUVD record EUVD-2026-141666 gives datePublished "Dec 2, 2026" and CVSS 4.0 9.3 for CVE-2026-137330. Style: no em dash in reader-facing prose (headings excepted), no IOC values, no workflow vocabulary beyond #2. Classification, verification values and priorities hold (Mitel high is defensible under the critical disqualifier "patches >= 1 week old without new exploitation"; Zimbra and vBulletin notable).

### Verdict

NEEDS_FIXES (truth: 3, editorial: 2, advisory: 4)

Coverage: no missed angle found (one general search for in-window exploited flaws surfaced nothing dated 2026-12-02).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: dffe5ea84a
  url_or_quote: "CVE-2026-137843 (8.1), a bypass through the legacy GrantPermission request, has no public fix ([Rapid7 tracker, 2026-12-02](https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md))"
  summary: "the cited CVE-2026-50054 tracker page names CVE-2026-137843 only inside a link URL, calls it 'a separate authorization flaw' and says the legacy handler 'still reaches the writer'; it carries neither the 8.1 score nor 'no public fix' for it. Both are on the Rapid7 post's table (8.1 High, 'No public fix listed') and the tracker index (8.1 High Rapid7, 'No confirmed fix'), so split the clause and cite one of those for the CVE-2026-137843 half."
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 9f45210730
  url_or_quote: "The vendor's own patch note could not be read (HTTP 403 on every route), so the fixed builds rest on the write-up quoting it and on VulnCheck naming the Patch Level 1 builds."
  summary: "the vendor note https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2 reads through fetch_source.py extract (jina rung) in this iteration: 'Thu 19 Nov '26, 2:20pm ... Patches Released: vBulletin 6.2.4 Patch Level 1, 6.2.3 Patch Level 1, 6.2.2 Patch Level 1'. The unreadable claim is false as published, it is fetch-transport narration in a reader-facing field, and the run record repeats it (fetch_failures 'walled on every transport', and the Single-source note 'the vBulletin vendor note is walled'). Rewrite the note from the page and fix the run-record lines."
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-02/2026-12-02T1823Z-intel
  url_or_quote: "Published: vBulletin2Shell CVE-2026-137330 and the Rapid7 Zimbra disclosure as `notable` vulnerability entries, one update record on the Mitel MiCollab entry (CERT-FR alert ALE-018)."
  summary: "the run record's own frontmatter has entries_updated: 2 and updated_entry_ids lists both the Mitel entry and 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws (update record 2026-12-02T19:15:56Z, Zimbra 10.1.22 row); the notes account for one update record and never mention the nginx2root update or why Zimbra's release page was added to it. Add the second record to the Published line."
- code: F6
  category: strengthen-primary-source
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  url_or_quote: "The fixed builds are Patch Level 1 for 6.2.2, 6.2.3 and 6.2.4 ... ([Duarte Santos, 2026-12-02](https://duartecsantos.github.io/posts/vbulletin2shell/))"
  summary: "add the vendor's own patch note (https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2, read this iteration) as a source. It is dated 'Thu 19 Nov '26', lists the same three Patch Level 1 builds ('If you are using an older version of vBulletin, you should upgrade to vBulletin 6.2.4 Patch Level 1'), and describes the release as fixing 'search and private messaging APIs that could expose extraneous user information' without naming the RCE or unserialize(). The entry never tells the reader the builds have been available since 2026-11-19 or that the vendor's own note does not name this flaw; state both with that citation, and set the sourcing_note accordingly."
- code: F9
  category: surface-contradiction
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 916d60aa3f
  url_or_quote: "list the NGINX2Root patches as the release's one security fix: CVE-2026-123007, CVE-2026-123633, CVE-2026-113425, CVE-2026-118899 and CVE-2026-97629"
  summary: "Zimbra's row is headed 'Fixed multiple NGINX2Root vulnerabilities' and lists CVE-2026-97629, but nginx.org's advisories page lists it as 'Session forgery when using TLS session tickets', 'Not vulnerable: 1.31.7+, 1.30.6+', i.e. an October flaw, and the store carries it on 2026-10-20/nginx-three-unauth-heap-corruption-flaws-fixed-1-30-6. The nginx2root entry's own list of ten November flaws (nginx.org, 1.31.9 and 1.30.7) does not include it. The section and the record summary repeat Zimbra's label for all five ids with no word on the mismatch, so a reader will look for CVE-2026-97629 among the nginx2root flaws. Say that Zimbra files it in the same row although nginx.org lists it among the October fixes (1.30.6 and 1.31.7), in the section and the record summary."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 433568dbf1
  url_or_quote: "an executable, three batch scripts, a text file, an LSASS dump file and a registry-hive file"
  summary: "(low confidence) CERT-FR's page lists only paths (C:\\Windows\\Temp\\i.exe, agent.bat, m8.bat, c.bat, o.txt, lsass.dmp, sec.hiv) with no description of what they are; 'LSASS dump file' and 'registry-hive file' are the entry's reading of the names. The same wording is in the Detection line (claim b695f3d8c5), the record summary (feec1e689f) and the action ('credential-dump and staging files CERT-FR lists'). Say 'files named lsass.dmp and sec.hiv' or attribute the reading."
- code: F14
  category: quantifier-without-source
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 9a620413cb
  url_or_quote: "the patch route through KB000129195, which is available only through a Mitel partner"
  summary: "(low confidence) CERT-FR says 'L'obtention de l'accès à la base de connaissance se fait en contactant le partenaire agréé Mitel'; Mitel's page offers the partner route to those who lack portal access ('If you do not have access to this link, please contact your Mitel Authorized Partner') and the entry's own body and sourcing note describe a customer portal. 'Only' is not on either page and sits against the entry's own text; attribute the route to CERT-FR without the exclusivity."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: c50d01a250
  url_or_quote: "leave a persistent loginAs grant once a payload or hijacked session supplies the victim's authority"
  summary: "(low confidence) Rapid7 says 'The XSS findings provide the victim's authenticated session without revealing their credentials' and its tracker says 'temporary same-origin script execution supplies that authority'; neither describes a hijacked session, and the body (correctly) says 'through the victim's authenticated session'. Align the summary with the body's wording."
- code: F8
  category: needs-more-research
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 392f0c9309
  url_or_quote: "On the server, the web server or PHP worker spawning a shell, or reading the forum's configuration file, is the matching host signal."
  summary: "(low confidence) the write-up presents the configuration-file read as what the web server user can do after exploitation ('The web server user can read the forum's configuration file, and through it the database'), not as telemetry; a PHP application reads its own configuration on every request, so a bare file-read signal does not discriminate. Keep the shell-spawn signal and say the config read matters only from a spawned child process."
```

## Retro

- The CERT-FR cached body was cut before the revision table, so the date statement needed a second, fresh read plus the `/json/` record; a cache that kept the page tail would have saved two fetches.
- The scope's passages for the Rapid7 tracker clause pointed at a different CVE's row, so the adjacency defect on the 50054 page only showed when I read that page whole; a passage that echoes the cited page's own text for the clause's CVE id would surface such gaps sooner.
- A one-line "fetch failure" in the run record sent me to retry the walled vendor page, which paid off; flagging every `fetch_failures` entry in the scope header would make that retry routine.
