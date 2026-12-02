**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T19:31:30Z · ended_at=2026-12-02T19:45:00Z · duration_seconds=810

## Verification report: 2026-12-02T1823Z-intel (iter3, role post-fix)

### Deltas

- Zimbra, CVE-2026-137843 clause and summary: confirmed fixed. The clause now cites the Rapid7 post, whose table row reads "Legacy GrantPermission bypass | 8.1 High | No public fix listed"; the summary says "once a payload supplies the victim's authenticated session", matching the post ("The XSS findings provide the victim's authenticated session"). The CVE-2026-50054 half cites the per-CVE tracker page ("Zimbra rejects that right in ZCS 10.1.20"). No new defect in the remediated text.
- vBulletin vendor patch note: confirmed fixed. The note is readable (this iteration it also answered the direct extract rung): "Thu 19 Nov '26, 2:20pm", "Security issues have been found in the search and private messaging APIs that could expose extraneous user information", the three Patch Level 1 builds and "If you are using an older version of vBulletin, you should upgrade to vBulletin 6.2.4 Patch Level 1". Body, summary and sourcing note state it correctly and do not name the flaw. One residue in the sourcing note (finding #4). The Detection host signal now reads as a spawned child process only, derived from `shell_exec("id")`; the configuration-file read is gone from it. The run record has no vBulletin fetch_failures row, lists a jina bridge use and carries the single-source line.
- nginx2root update section and record summary: confirmed fixed. nginx.org lists CVE-2026-97629 as "Session forgery when using TLS session tickets", "Not vulnerable: 1.31.7+, 1.30.6+", and the HTTP/2, mail-proxy and TLS 1.3 rows as "Not vulnerable: 1.31.9+, 1.30.7+". Zimbra's 10.1.22 page (Release Date Dec 02, 2026) lists exactly the five ids the section names. The store's 2026-10-20 nginx entry holds CVE-2026-97629 as the October session-ticket flaw, so the run record's "October flaw" holds. One depth point (finding #7).
- Mitel: confirmed fixed. CERT-FR's indicator list contains `C:\Windows\Temp\lsass.dmp` and `C:\Windows\Temp\sec.hiv`; the section, Detection, record summary and action name them as CERT-FR lists them; the exclusivity word is gone and the section says the KB access is obtained through a Mitel partner, which CERT-FR states ("L'obtention de l'accès à la base de connaissance se fait en contactant le partenaire agréé Mitel"). Residues: findings #5, #3, #9, #10.
- Run record: confirmed. Published line accounts for both update records and the nginx2root reason; the jina bridge use is present; entries_published 2, entries_updated 2 and updated_entry_ids match disk; the Rapid7 feed item (2026-12-02T10:18Z) is in probe.json; the KEV count claim holds (catalogue 2026.11.30, nothing newer).

### F3 Citation does not support the claim

#1. 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, `cves[CVE-2026-50054].affected`: "ZCS 10.1.16 through 10.1.19 (Rapid7 tracker)". The cited per-CVE tracker page (read fresh via raw.githubusercontent.com, GitHub's own render returned 503) says "affected_versions: ZCS 10.1.16 through 10.1.19; introduced release unknown". The hedge is dropped, so a server on a release before 10.1.16 reads as unaffected. Add "earliest affected release unknown".

#2. Same entry, `cves[CVE-2026-93627]`, `[CVE-2026-93628]`, `[CVE-2026-93629]` `.affected`: "10.1.16 and 10.1.21 to 10.1.22 (Rapid7 tracker)", and the Exposure line "the calendar forgeries as affecting 10.1.16 and 10.1.21 through 10.1.22". Rapid7's per-CVE tracker pages for the three read "affected_versions: ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown". The entry presents the listed builds as the whole affected set (10.1.17 to 10.1.20 look unaffected) and drops the tracker's statement that the range is incomplete. Carry the hedge in the three strings and in Exposure. (CVE-2026-93648 and CVE-2026-137843 carry "exact introduced release unknown" or a plain 10.1.0 to 10.1.22 range, so their upper bounds hold.)

#3. (low confidence) 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, body: "delivered through knowledge-base article KB000129195 on Mitel's customer portal, or an upgrade to a later release that Mitel does not name; Mitel's partners can supply it". Mitel's page says "If you do not have access to this link, please contact your Mitel Authorized Partner for support"; it does not say partners supply the patch or call the KB a customer portal. CERT-FR (not the cited page for this clause) says KB access is obtained through the authorised partner. F3, reword to "Mitel directs customers without access to the article to an authorised partner for support".

### F14 Quantifier without source

#4. 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request, `sourcing_note`: "Duarte Santos is the discoverer and the only source for the mechanism, the proof of concept, the fix instructions and the mitigation". The vendor note the entry cites also gives fix instructions ("download the patch for your version from https://members.vbulletin.com/patches.php and upload the included files to your server"; "If you are using an older version of vBulletin, you should upgrade to vBulletin 6.2.4 Patch Level 1"), and the note's next sentence says so. Drop "the fix instructions" from the only-source list.

### F5 Claims missing inline citation

#5. 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, section "Update — 2026-12-02T19:01:35Z": "Mitel's advisory is unchanged at revision 2.0, so the affected range, the patch and the access restriction above stand." The sentence has no citation and no as-of date; the paragraph's only citation is CERT-FR, which says nothing about Mitel's revision. Mitel's page read this iteration does show "Last Updated: 2026-11-24 / Revision: 2.0", so the fact holds. Cite the Mitel advisory and say "as of 2026-12-02" (the record summary repeats the claim and needs the same date).

### F8 Needs more research

#6. 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, body paragraph on the iCalendar flaws: "let an unauthenticated sender cancel or modify an existing meeting (CVE-2026-93627), change an attendee's response (CVE-2026-93628) ... with no action by the recipient". Rapid7's comparison table gives the prior state each needs: "Existing UID, organizer and current sequence" and "Existing UID, organizer, attendee and current sequence", and the post adds "For an event shared with the attacker, the legitimate invitation already exposes the UID, organizer, sequence and attendee addresses needed by the first two attacks." The entry drops that precondition from the paragraph, the cves rows and Exposure; it is the discriminator that tells a responder who can reach these two flaws. Add one clause.

#7. (low confidence) 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws, section "Update — 2026-12-02T19:15:56Z": the entry's five headline flaws are CVE-2026-123007, -123633, -121810 (HTTP/3), -123634 (resolver) and -113425; Zimbra's row lists neither CVE-2026-121810 nor CVE-2026-123634 and says only "the applicable upstream security patches". The section notes the CVE-2026-97629 oddity but not that two of the five are absent from the row. F8, judgment call.

#8. (low confidence) 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request: "says its research turned up six more vulnerabilities in vBulletin". The write-up's table gives status: "Unauthenticated disclosure of all private messages via Broken Access Control CVE-2026-137328 | 7.5 High | Patched 19 Nov", "CVE-2026-137329 | 6.5 Medium | Patched 19 Nov" and four "Redacted until fixed | Reported". Saying that two carry ids and shipped in the 2026-11-19 builds (which also explains the vendor note's search and private messaging wording) and four remain unfixed would tell a SOC what to watch. F8, judgment call.

### F11 Editorial / less-is-more flags

#9. 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection: "files named lsass.dmp and sec.hiv in the temp directory" (Detection, section, record summary, actions[0]). The style rule is zero file-name indicators. These are generic artefact names, not attacker-unique ones, and the previous wording ("LSASS dump", "registry hive") was an unsupported reading, so this is the editor's call: keep the names or say "two further files CERT-FR lists in the Windows temp directory".

#10. Same entry, body: "CERT-FR lists the advisory on 2026-11-17 (...) and, in an alert of 2026-12-02 (translated from French), says it knows of several compromises through them". "them" has no plural antecedent; say "through the five flaws".

### Verdict

NEEDS_FIXES (truth: 3, editorial: 2, advisory: 5)

Coverage: no missed angle found. KEV (catalogue 2026.11.30) holds no addition in the window, the CERT-FR alert and Zimbra's 10.1.22 row are both used, and two web searches for a December 2026 exploited-vulnerability or BACS warning surfaced nothing dated in the window.

All 75 claims in the scope carry a row in `verification.iter3.claims.yaml`: 68 ok, 7 non-ok (60cb5f78f0, c3bd54bf52, 6fcb89d673, 866760164c F3; 934fd05f3b F14; 254727cf85 F5; 1ef9175f07 F3 low confidence). Truth checks that held: every CERT-FR, Mitel, NCSC-NL, BSI, APEX, nginx.org, Zimbra, Rapid7, tracker, VulnCheck, EUVD and vBulletin statement named in the scope; the evidence quote and its French original; `updated_at` equals the `at` of each last update record; record summaries match their sections; `fields` cover every changed line; dates (CERT-FR JSON "Version initiale" 2026-12-02, Rapid7 timeline 2026-12-02, vendor note 2026-11-19, VulnCheck and EUVD 2026-12-02).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 60cb5f78f0
  url_or_quote: "cves[CVE-2026-50054].affected: \"ZCS 10.1.16 through 10.1.19 (Rapid7 tracker)\""
  summary: "the cited per-CVE tracker page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-50054.md, read fresh via raw.githubusercontent.com) says 'affected_versions: ZCS 10.1.16 through 10.1.19; introduced release unknown'; the entry drops the hedge, so a reader on a release before 10.1.16 reads as unaffected. Add 'earliest affected release unknown' to the field."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: c3bd54bf52
  url_or_quote: "cves[CVE-2026-93627/93628/93629].affected: \"10.1.16 and 10.1.21 to 10.1.22 (Rapid7 tracker)\"; Exposure: \"the calendar forgeries as affecting 10.1.16 and 10.1.21 through 10.1.22\""
  summary: "Rapid7's per-CVE tracker pages for CVE-2026-93627, -93628 and -93629 read 'affected_versions: ZCS 10.1.16 and 10.1.21 through 10.1.22; complete range and introduced release unknown'. The entry presents the listed builds as the affected set (a reader on 10.1.18 reads as unaffected) and drops the tracker's own statement that the range is incomplete. Carry the hedge in the three cves[].affected strings and in the Exposure line (claim ids 6fcb89d673 and 866760164c are the other two cves rows)."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 934fd05f3b
  url_or_quote: "Duarte Santos is the discoverer and the only source for the mechanism, the proof of concept, the fix instructions and the mitigation"
  summary: "the vendor note the entry itself cites (https://forum.vbulletin.com/.../4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2) also carries fix instructions: 'download the patch for your version from members.vbulletin.com/patches.php and upload the included files' and 'If you are using an older version of vBulletin, you should upgrade to vBulletin 6.2.4 Patch Level 1'. The next sentence of the note says as much. Drop 'the fix instructions' from the only-source list."
- code: F5
  category: missing-citation
  class: revision
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 254727cf85
  url_or_quote: "Mitel's advisory is unchanged at revision 2.0, so the affected range, the patch and the access restriction above stand."
  summary: "section 2026-12-02T19:01:35Z closes with a status claim about Mitel's page that has no inline citation and no as-of date (the paragraph's only citation is CERT-FR, which says nothing about Mitel's revision). Mitel's page read this iteration does show 'Last Updated: 2026-11-24 / Revision: 2.0', so the fact holds. Cite the Mitel advisory and write 'as of 2026-12-02' (the record summary repeats the claim and needs the same date)."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
  claim_id: 5be6fa5ba7
  url_or_quote: "let an unauthenticated sender cancel or modify an existing meeting (CVE-2026-93627), change an attendee's response (CVE-2026-93628) ... with no action by the recipient"
  summary: "Rapid7's comparison table gives the prior state each forgery needs: 'Existing UID, organizer and current sequence' (CVE-2026-93627) and 'Existing UID, organizer, attendee and current sequence' (CVE-2026-93628), and the post adds 'For an event shared with the attacker, the legitimate invitation already exposes the UID, organizer, sequence and attendee addresses needed by the first two attacks.' The entry drops that precondition from the paragraph, the cves rows and Exposure, which is the discriminator a Tier 2 responder needs to judge who can reach these two flaws. Add one clause."
- code: F8
  category: needs-more-research
  class: count
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: 0c7adfd198
  url_or_quote: "patches it calls NGINX2Root for the bundled NGINX proxy component ... under CVE-2026-123007, CVE-2026-123633, CVE-2026-113425, CVE-2026-118899 and CVE-2026-97629"
  summary: "(low confidence) the entry's own five headline flaws are CVE-2026-123007, -123633, -121810 (HTTP/3) and -123634 (resolver) and -113425; Zimbra's row lists neither CVE-2026-121810 nor CVE-2026-123634 and Zimbra says only 'the applicable upstream security patches'. The update section notes the CVE-2026-97629 oddity but not that two of the five headline flaws are absent from the row, which a Zimbra operator needs to know when reading 'NGINX2Root patches'. Judgment call, hence low confidence."
- code: F8
  category: needs-more-research
  class: count
  entry: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
  claim_id: 77b46e56a1
  url_or_quote: "says its research turned up six more vulnerabilities in vBulletin"
  summary: "(low confidence) the write-up's table gives their status: 'Unauthenticated disclosure of all private messages via Broken Access Control CVE-2026-137328 | 7.5 High | Patched 19 Nov', 'CVE-2026-137329 | 6.5 Medium | Patched 19 Nov', and four rows 'Redacted until fixed | Reported'. The entry says only 'six more'. Stating that two already carry CVE ids and shipped in the 2026-11-19 builds (which would also explain why the vendor note describes search and private messaging API issues) and that four remain unfixed would tell a SOC what to watch."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  claim_id: 1ef9175f07
  url_or_quote: "delivered through knowledge-base article KB000129195 on Mitel's customer portal, or an upgrade to a later release that Mitel does not name; Mitel's partners can supply it"
  summary: "(low confidence) Mitel's page says 'If you do not have access to this link, please contact your Mitel Authorized Partner for support'; it does not say partners supply the patch or call the KB a customer portal. CERT-FR (not the cited page for this clause) says access to the KB is obtained by contacting the authorised partner. Reword to 'Mitel directs customers without access to the article to an authorised partner for support'."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  url_or_quote: "files named lsass.dmp and sec.hiv in the temp directory"
  summary: "the style rule is zero file-name indicators; Detection, the new section, the record summary and actions[0] now name two CERT-FR indicator-list files. They are generic artefact names rather than attacker-unique ones and the previous reading ('LSASS dump', 'registry hive') was an unsupported interpretation, so this is the editor's call: either keep the names or say 'two further files CERT-FR lists in the Windows temp directory'."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  url_or_quote: "CERT-FR lists the advisory on 2026-11-17 (...) and, in an alert of 2026-12-02 (translated from French), says it knows of several compromises through them"
  summary: "'them' has no plural antecedent (the clause's subject is 'the advisory'); say 'through the five flaws'."
```

## Retro

- The ledger's cached bodies held the tracker README and one per-CVE page, so the dropped "complete range and introduced release unknown" hedge on the other per-CVE pages only surfaced by fetching them one by one (GitHub's rendered pages returned 503 on re-read, raw.githubusercontent.com worked).
- Change: when a cited page is a tracker or index, have the ledger cache the linked per-item pages for the cited ids, and make `fetch_source.py` fall back to raw.githubusercontent.com for github.com blob URLs.
