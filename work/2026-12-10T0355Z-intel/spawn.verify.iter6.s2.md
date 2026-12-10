# Brief verify.iter6.s2: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter6.s2.yaml. Write verification.iter6.s2.claims.yaml, verification.iter6.s2.findings.yaml and verification.iter6.s2.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter6.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter6.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (improvement, fields body)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update, fields actions, body, cves, sources)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T06:06:45Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 18 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 149 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 122 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 22 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F18 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) actions[1] ends with 'review w3wp.exe child processes since 2026-12-09', which restates the body's Detection line (the IIS worker process w3wp.exe starting the Visual Basic compiler or cmd.exe, Huntress) and CERT-EU's w3wp… | applied: NemesIIS actions[1]: the w3wp.exe hunting tail dropped; the key and secret rotation stays.
- 5. F3 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: Read fresh this iteration, the cited blog (Update December 7: 'EOMT script has been now fully updated (and instructions below are updated also)'; Updated Dec 08, 2026, Version 9.0) gives the commands '.\\EOMT.ps1 -CVE "CVE-2026-145693"' fo… | applied: Exchange: Microsoft's blog was revised 2026-12-07/08 (fresh read: the Mitigation Tool is now run with its -CVE parameter set to CVE-2026-145693); body and actions[0] now state that, the CVE-2026-42897 wording stays attributed to the mitiga…
- 6. F18 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: actions[1] restates the Detection paragraph ('a file added under the temporary directory that Fortinet says can be checked with `diagnose system filesystem list tmp`') and the Defender takeaway ('run Fortinet's compromise check on every Fo… | applied: FortiManager actions[1] dropped (restated Detection and the immediate action); actions[0] stays.

## Notes from the main agent

- Iteration 5 fixes (8 findings, 7 applied, #7 Shibboleth immutable-record residual declined): the action-padding class was swept across every entry of the fire: actions[1] dropped on Apereo, Cisco and FortiManager (each restated Detection or the takeaway), the NemesIIS hunting tail dropped; Synology and Shibboleth were dropped in earlier iterations. TeamViewer title now hedges ("could allow"). F5 sourcing_note says "No cited source".
- Exchange OWA (2026-12-07 entry): the fire's record is now a reader-facing update, not an internal kev-tag. A fresh read of the Exchange Team blog (revised 2026-12-07 and 2026-12-08) shows the Mitigation Tool is now run with the CVE parameter set to CVE-2026-145693; the body, actions[0] and a new "Update" section state that, and the CISA catalogue feed is a new corroborating source for the KEV listing (cves[].status cisa-kev). The pre-existing body was written from the 2026-12-06 version of the blog.
- verify_in_this_iteration: the Exchange body paragraph on the Mitigation Tool, actions[0] and the new Update section; the NemesIIS actions[1]; the TeamViewer title; the F5 sourcing_note.
