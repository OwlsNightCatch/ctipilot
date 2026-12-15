# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields sources, body)
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (update, fields body, headline, immediate_action, sources, summary, cves)
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques, verification)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:01:22Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 85 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: The advisory's Solution table lists fixed builds for PAN-OS 12.2, 12.1, 11.2, 11.1 and 10.2 and Prisma Access, but its row "All older unsupported PAN-OS versions | | Upgrade to a supported fixed version." gives no fixed build for those bra… | applied: PAN-OS headline now says "a fixed build is listed for every supported branch" (116 chars).
- 5. F4 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: (low confidence) The 2026-12-15 section and the headline now say the fixed-version table lists a fixed build for every supported branch (the cached advisory's Solution table shows an "Upgrade to ..." build on each row), so a mitigation-onl… | applied: PAN-OS cves[].status drops mitigation-only: every supported branch has a fixed build and unsupported releases are told to upgrade (passage re-read in the advisory); the workaround stays in the body.
- 17. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: SecurityWeek's page links both primary posts: 'VulnCheck security researcher Patrick Garrity [says](https://www.linkedin.com/posts/patrickmgarrity_...)' and 'Palo Alto Networks’ Unit42 researchers [said](https://github.com/PaloAltoNetworks… | applied: Vite sourcing_note says only that SecurityWeek relays VulnCheck's and Unit 42's statements.
- 18. F8 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: The cited SecurityWeek page continues 'The attacks continued with restriction bypass and OS command execution, followed by reconnaissance and the delivery of a Rust-compiled loader meant to unpack and inject a Havoc Demon implant', and Uni… | applied: Vite section and Detection line carry SecurityWeek's continuation (restriction bypass, OS command execution, reconnaissance, Rust-compiled loader meant to inject a Havoc Demon implant), passage re-read.
- 19. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: SecurityWeek gives the within-24-hours timing and the AI/infrastructure credential targeting to VulnCheck only ('started less than 24 hours after the CVE identifier was issued'; 'Lots of the activity targets credentials for AI and infrastr… | applied: Vite record summary attributes timing and credential targeting to VulnCheck and the file-read attacks to Unit 42.
- 20. F4 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) 'honeypot' (also in the summary 'Lupovis, from honeypot sensors', the section 'Lupovis, a honeypot vendor' and the sourcing_note 'honeypot-sensor observations') appears on no cited page: the Lupovis post says only 'our Vit… | applied: "honeypot" replaced with "sensors" in the Vite summary, body, section and sourcing_note, the run record's sources_changed row and the lupovis-blog source note.
- 23. F11 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: The section describes returning the victim's private SSH key and reading the macOS Keychain item, which Lupovis maps to T1552.004 (Private Keys) and T1555.001 (Keychain); neither id is in techniques[]. | applied: Vite techniques gain T1552.004 and T1555.001 (both active).
- 24. F3 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow: record summary (updates[] 2026-12-15T04:37:10Z) dates PK Softech's statement to 2026-12-14, but watson.ch (https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein) says only 'er… | applied: PK Softech record summary says "told watson.ch (reported 2026-12-14)".

## Notes from the main agent

- Etherscan status page: the extract carries no date; the raw HTML (`quote-bodies/b04186c9ee0bb64f.html.txt`) prints "Posted Dec 14, 2026" with `data-datetime-unix="1797229072000"` = 2026-12-14 06:17:52 UTC. The NemesIIS sourcing_note and the two "Etherscan, 2026-12-14" cites rest on that.
- AIR page: "385 repositories across about 50 hijacked accounts" in the summary and "By 10 December AI Hulud had reached more than 400 repositories in about 50 accounts" in the body, both AIR; Dark Reading relays the second.
- Microsoft DEUTZ page: "to fully or partially automate the attack", "this incrementing has not been directly confirmed by our own data", and the Startup-folder paragraph are in the cached extract.
- Huntress page: the "Cloudflare WARP and several commercial VPN exits ... thousands of legitimate users" line sits in its blocking-guidance paragraph.
- verify_in_this_iteration: the PAN-OS `mitigation-only` status was dropped because every supported branch lists a fixed build (re-read the advisory's Solution table, and the unsupported-versions row).
- verify_in_this_iteration: the Vite Detection clause and section sentence added from SecurityWeek (Havoc Demon loader continuation).
