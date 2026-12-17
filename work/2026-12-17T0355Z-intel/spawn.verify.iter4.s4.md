# Brief verify.iter4.s4: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter4.s4.yaml. Write verification.iter4.s4.claims.yaml, verification.iter4.s4.findings.yaml and verification.iter4.s4.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter4.s4` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter4.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md (update, fields actions, body, evidence, sources, sourcing_note, summary)
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md (update, fields body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:42:18Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 98 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 18. F3 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: The cached CCCS page is 'F5 security advisory (AV26-461) - Update 1' with date_published 2026-05-13 (dcterms.issued) and date_modified 2026-12-16; its text reads 'Date: May 13, 2026 Updated: December 16, 2026'. The inline label and the sou… | applied: F5: CCCS labelled 2026-05-13 inline and in sources[], Update 1 of 2026-12-16 named in prose
- 19. F3 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: (low confidence) SecurityWeek quotes F5 only as 'In appliance mode deployments, a successful exploit can allow the attacker to cross a security boundary.' No cited page says which boundary, or that it is the one Appliance mode enforces; 't… | applied: F5 Exposure and takeaway: a security boundary, Appliance mode in use
- 20. F3 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: (low confidence) The earlier fire's append-only record summary still asserts the 16.1 branch is 'past end of technical support'. The cited EUVD record only lists 'F5 BIG-IP 16.1.0 <*' with the generic note 'Software versions which have rea… | declined: The 2026-10-21 record summary is an earlier fire append-only record and cannot be rewritten; body, cves, actions and takeaway no longer state it
- 21. F11 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: (low confidence) The undated evidence quote now sits beside actively-exploited and cisa-kev; the Update section says SecurityWeek's 2026-05-14 statement is superseded for this flaw, so the quote reads as current unless the reader finds tha… | applied: F5 undated SecurityWeek evidence quote dropped
- 23. F11 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: (low confidence) Residual of the iteration-2 length finding (delta 27): the takeaway was cut to the decision (now 48 words), but the main analysis still runs 250 words (Exposure alone 90) for a `routine` incident with no vector, actor or b… | applied: Bedag Exposure: police-operations sentence cut

## Notes from the main agent

- Redis page carries two states: the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line and says the secrets were "likely" obtained (Aikido's hedge). The keyring path, `rpm --import` and pin-or-mirror advice are StepSecurity's.
- F5 and CODESYS: source labels are publication dates (CCCS 2026-05-13, MSRC 2026-12-08 on the NemesIIS entry); a living page's change is named in prose ("Update 1 (2026-12-16) of its F5 advisory AV26-461"). No page names F5 16.1 as past end of technical support; the entry no longer says it. The 2026-10-21 F5 record summary is an earlier fire's append-only text and is a logged residual.
- FortiWeb moved to critical on CISA's KEV listing of 2026-12-16 (v4.95 class: unauthenticated management GUI, exploitation confirmed, no workaround listed). SAP stays `high` (NetWeaver AS ABAP is outside the v4.95 class, declined three times) and Oracle stays `single-source` (declined).
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract. The page says the patch was deployed to appliances with automatic patching on, not that this is the default.
- BACS: the report PDF's text is flattened (words split by spaces, "User - Agent s"); the User-Agent and egress passages are separate bullets.
- tl incident entry: the 20 Minutes article of 2026-12-16 dates the start to "Tuesday evening"; the entry carries no derived calendar date.
