# Brief verify.iter6.s3: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter6.s3.yaml. Write verification.iter6.s3.claims.yaml, verification.iter6.s3.findings.yaml and verification.iter6.s3.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter6.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter6.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields body, sources, sourcing_note)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (correction, fields body, cves, sources, sourcing_note, tags, evidence)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:18:05Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: (pre-existing) text from run 2026-12-10T0355Z, not changed by this fire. The PSIRT page at https://security.paloaltonetworks.com/CVE-2026-0342 says: 'SSL Decryption is only required for these Threat IDs when inspecting SAML traffic to a Ma… | applied: PAN-OS: Defender takeaway states that SSL decryption is needed only for SAML traffic to a management interface and that Captive Portal is not covered (PSIRT passage and its 2026-12-10 timeline note re-read); this fire's record is now a non…
- 12. F11 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin: Advisory: the verbatim Forescout quote carries the attacker-chosen account name, an indicator-class string the entry's prose, Detection line and action all avoid naming. Consider a quote that states the mechanism without the account name (… | applied: Contracon evidence quote: the Forescout clause that the account is recreated if removed, without the attacker-chosen account name

## Notes from the main agent

- The PAN-OS entry's record for this fire was an internal KEV record; it is now a `correction` with a section, because the PSIRT page's timeline (2026-12-10, "Updated Workarounds and Mitigations section to clarify SSL Decryption requirements for Threat ID") shows the decryption condition changed and the entry's Defender takeaway had dropped it. The KEV listing is stated in that section too.
- Iteration 5 narrowed Xerox EC81xx back to the 123.xxx boundary only, because XRX26-022 lists no EC81xx row.
- Declined for the third time: DGFiP priority (advisory, low confidence).
- The Contracon evidence quote was replaced with a Forescout clause that carries no attacker-chosen account name.
