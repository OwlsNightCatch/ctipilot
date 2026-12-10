# Brief verify.iter4.s3: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter4.s3.yaml. Write verification.iter4.s3.claims.yaml, verification.iter4.s3.findings.yaml and verification.iter4.s3.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter4.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md
  - entries/2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter4.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields sources, body)
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, techniques, title)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:47:45Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 146 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 7. F3 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: (low confidence) NCSC-NL (https://advisories.ncsc.nl/advisory?id=NCSC-2026-0552) lists 'CVE-2026-145717 · CVSS 9.8 CVSS:3.1/AV:N/...' and never calls it the CVE record's score. F5's own CNA record, which the entry cites as the EUVD page (A… | applied: F5: NCSC-NL lists it as CVSS 3.1 9.8; the EUVD copy of F5's CNA record scores it CVSS 4.0 9.3 (cached EUVD body line 3 re-read), cited inline.

## Notes from the main agent

- Iteration 3 fixes (14 findings, 13 applied, #6 Infomaniak priority declined): NemesIIS Detection wording now Huntress's ("do not reliably show ... does not by itself show a server is patched"), GreyNoise dropped from the sourcing_note, Neuchatel clause dates its patch 2026-12-09, a day after Microsoft's release; the CVSS parenthetical and the reverse-shell clause were cut to hold the 550-word bound.
- FortiManager: summary, headline and immediate_action restored to the vendor's "may allow" modality; clusterd grammar fixed. F5: NCSC-NL's CVSS 3.1 9.8 and the EUVD copy of F5's CNA record's CVSS 4.0 9.3 are stated separately. Nestle summary dates the statement as reported on 2026-12-08. HashiCorp Exposure narrowed to the credentials, releases and distribution processes still under assessment (signing-key check is complete). ARTEX uses SpyCloud's own Moscow 04:00 to 13:00 wording. CODESYS entities[] now links the six product keys the update registered (record amended with entities). Run record KEV paragraph explains the facts-line count.
- Infomaniak stays routine: T1530 is mapped, so the routine-incident prose floor does not bind, and this update's new facts are the reader-facing delta.
- verify_in_this_iteration: the NemesIIS second and fourth paragraphs, the F5 first paragraph and the FortiManager summary, headline and immediate_action carry the largest text changes.
