# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md (update, fields actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title)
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

- 8. F3 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: (low confidence) BleepingComputer (datePublished 2026-12-08T11:41:24-05:00) says only 'In a statement published on its website and shared with BleepingComputer, Nestlé said it had engaged external cybersecurity experts' and gives no date f… | applied: Nestle: "said, in a statement reported on 2026-12-08, that it is investigating" (summary).
- 9. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: (low confidence) the cited bulletin (https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) says 'Our investigation into the exposure of the Signore1 signing key is complete and did not identify… | applied: HashiCorp Exposure: "the other credentials, releases and distribution processes HashiCorp has not finished assessing" (bulletin: signing key investigation complete, the rest ongoing, re-read).

## Notes from the main agent

- Iteration 3 fixes (14 findings, 13 applied, #6 Infomaniak priority declined): NemesIIS Detection wording now Huntress's ("do not reliably show ... does not by itself show a server is patched"), GreyNoise dropped from the sourcing_note, Neuchatel clause dates its patch 2026-12-09, a day after Microsoft's release; the CVSS parenthetical and the reverse-shell clause were cut to hold the 550-word bound.
- FortiManager: summary, headline and immediate_action restored to the vendor's "may allow" modality; clusterd grammar fixed. F5: NCSC-NL's CVSS 3.1 9.8 and the EUVD copy of F5's CNA record's CVSS 4.0 9.3 are stated separately. Nestle summary dates the statement as reported on 2026-12-08. HashiCorp Exposure narrowed to the credentials, releases and distribution processes still under assessment (signing-key check is complete). ARTEX uses SpyCloud's own Moscow 04:00 to 13:00 wording. CODESYS entities[] now links the six product keys the update registered (record amended with entities). Run record KEV paragraph explains the facts-line count.
- Infomaniak stays routine: T1530 is mapped, so the routine-incident prose floor does not bind, and this update's new facts are the reader-facing delta.
- verify_in_this_iteration: the NemesIIS second and fourth paragraphs, the F5 first paragraph and the FortiManager summary, headline and immediate_action carry the largest text changes.
