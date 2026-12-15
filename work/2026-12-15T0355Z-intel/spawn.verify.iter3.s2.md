# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (update, fields body, headline, immediate_action, sources, summary, cves)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, evidence, sources, sourcing_note, body)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:09:55Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F8 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The SSA-774070 page's Known Affected Products table (raw HTML rows desigo-cc-family, sentron-powermanager, sipass, siport, siveillance-video) also lists SiPass and Siveillance Video as "All versions affected by all CVEs" (CVE-2026-142748 a… | applied: NemesIIS section says Siemens added SENTRON Powermanager "to the list of affected products" (Siemens's own revision-note wording), no longer "alongside Desigo CC".
- 6. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: Microsoft's own list on the cited primary already carries SSH ('SSH: Private keys and configuration', and T1552.004 'SSH private keys'), so Field Effect does not add SSH keys; only stored Wi-Fi keys are Field Effect's addition (the entry's… | applied: DEUTZ: Field Effect adds stored Wi-Fi keys only, and has not determined whether the uploads relate to the malware.
- 7. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft: 'we assess that this supply-chain attack was conducted using an AOF, potentially ARTEX-derived, though we have lower confidence in attributing the activity to a specific framework.' The lower confidence attaches… | applied: DEUTZ sourcing_note puts the lower confidence on naming a specific framework, not on the framework's use.
- 8. F14 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) Microsoft's guidance is 'Isolate devices with confirmed malicious execution', 'Review devices that received the payloads even if no execution was recorded' and 'Determine exposure before closing the incident'; it never say… | applied: DEUTZ takeaway: review every host that ran the updater since 2026-12-02 and treat any that received the payloads as exposed.

## Notes from the main agent

- Czech Novinky clause: the Novinky.cz page is Czech and its headline says Microsoft fixed the flaw two days before the attack ("dva dny před útokem"); the body says "Tuesday 8. prosince" for the announcement and fix. The entry states only the headline's "two days before the attack".
- NemesIIS: "to the list of affected products" is Siemens's own V1.2 revision-note wording ("Added SENTRON Powermanager V8, V9, and V10 to the list of affected products").
- Booba: the 2026-12-09 Wednesday date is the one the Nau.ch article of 2026-12-11 gives for ransomware.live's listing ("the Wednesday before" a Friday article).
- verify_in_this_iteration: Dystopia's LeMagIT and BleepingComputer sentence now states both accounts of the leak site.
