# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-05T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-05T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-05T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-05T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-05T0355Z-intel --diff --out work/2026-12-05T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md (update, fields title, headline, summary, tags, cves, sources, evidence, sourcing_note, body)
- Run record: runs/2026-12-05/2026-12-05T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-05T0355Z-intel --pre-verify at 2026-12-05T05:18:25Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 8 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 59 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 88 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 7 source date(s) match the publication date their page marks; 9 page(s) mark none; 5 not in the cache
  - summary: 67 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-05T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-05T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-05T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 10. F4 runs/2026-12-05/2026-12-05T0355Z-intel: The Zimbra record (fields title, headline, summary, techniques, cves, sources, sourcing_note, body) and its section mention no Metasploit module, so "and modules" does not describe it (the module wrap-up was read but not recorded). The fet… | applied: Run notes: "and modules" removed from the Zimbra clause; the gaps line now says three more sources returned a login wall, an empty body or a navigation shell.
- 15. F13 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev: (low confidence) NCSC's post does restate 'the Cisco PSIRT became aware of active exploitation', but CISA's alert (https://www.cisa.gov/news-events/alerts/2026/09/30/cisa-adds-one-known-exploited-vulnerability-catalog) says only 'based on… | applied: Cisco sourcing_note reworded: NCSC restates Cisco's statement, CISA's listing names no source for its evidence.
- 16. F3 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: The cited EUVD-2026-141864 page only lists the advisory URL under References (https://support.pingidentity.com/s/article/PingIDM-SECADV202607) and says nothing of a customer sign-in, so it carries 'which the records link' but not 'sits beh… | applied: Ping entry: the login-wall statement is removed from headline, summary, sourcing_note and body (a fetch result is never a claim about a source); the body says the records link the advisory and that neither they nor CISA say which flaw was…
- 17. F6 2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm: (low confidence) Every source is a national or EU CERT-class page on Ping Identity's product; the vendor advisory (https://support.pingidentity.com/s/article/PingIDM-SECADV202607) is login-walled, so no vendor PSIRT page is reachable, and… | declined: Low confidence. The advisory page is not readable by any transport, so it cannot be listed as a source the page checks can read; the body names the advisory id and the action tells readers to read it.
- 27. F4 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: The title dates the download itself to 2026-12-04, but Fuites Infos says 'Le 4 décembre, les systèmes de sécurité de l'hébergeur ont détecté qu'un téléchargement non autorisé avait eu lieu' and 'La partie de la notification consultée ne da… | applied: Infomaniak title says "detected on 2026-12-04".
- 28. F4 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: Same date defect as the title: the sources date the detection and the customer e-mail to 2026-12-04, not the download (Fuites Infos: 'ne date pas l'intrusion'); the body states the intrusion is undated. Write 'detected on 2026-12-04'. | applied: Infomaniak headline says "detected 2026-12-04".
- 29. F4 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) Neither cited page says the e-mail text is unpublished; Fuites Infos refers to 'La partie de la notification consultée', and both outlets paraphrase it. What the pages support is that neither outlet reproduces the full tex… | applied: sourcing_note says the full text is not reproduced by either outlet.
- 30. F3 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: (low confidence) Fuites Infos states only 'Infomaniak ne communique pas le nombre de clients, de sites ou de personnes concernés' and that the part consulted does not date the intrusion or mention a data-protection authority; it says nothi… | applied: Summary now says what Fuites Infos states (no customer count, no intrusion date) and that no source names a vector, actor or Swiss public body.
- 31. F11 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily: A routine incident with no access vector, actor or behaviour beyond impact should be two sentences at most; the main paragraph has three long sentences before the Exposure and Defender takeaway lines, the third restating what the summary a… | applied: Main paragraph trimmed to the notice, the per-customer list and the relevance ground.

## Notes from the main agent

- Fixes applied after iteration 1 are listed in remediation.iter1.txt with decisions. Declined: the Zimbra README date label (7), the Ping advisory URL as a source (17), CODESYS priority (25) and CODESYS epss (26, EUVD prints 0.97 with no unit, FIRST.org returns 0.01994 for 2026-12-04).
- The Ping entry no longer states that the vendor advisory is login-walled in any reader text: a fetch result is not a claim about a source. Judge its new wording against the CISA alert and the two EUVD records.
- Zimbra: the added section paragraph rests on the cached per-CVE page https://raw.githubusercontent.com/jburgess-r7/zimbra-vulnerability-tracker/main/vulnerabilities/CVE-2026-137848.md and the README index counts (44 "No confirmed fix" rows, counted on the cached README).
