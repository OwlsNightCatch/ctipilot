# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-02T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2027-01-02T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2027-01-02T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-02T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-02T0355Z-intel --diff --out work/2027-01-02T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors.md (update, fields actions, body, cves, entities, evidence, headline, references, sources, sourcing_note, summary, title, verification)
  - entries/2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets.md (update, fields actions, affected_products, body, entities, evidence, headline, sources, summary, techniques, title)
- Run record: runs/2027-01-02/2027-01-02T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 89 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-02T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2027-01-02T0355Z-intel/verification.iter3*.findings.yaml and work/2027-01-02T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: Foxit limits the deletion to its own sync: 'delete all client secrets used for Foxit directory sync, including older and replacement secrets'. 'every Entra ID sync secret' drops that limit and reads as every sync secret in the tenant, othe… | applied: "every Foxit directory-sync client secret" | now: "…may be exposed, and it confirms unauthorised eSign account access and API credential use. The incident is not yet fully contained: delete every Foxit directory-sync client secret and replace eSign API keys."
- 4. F3 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets: The 2 January page says 'If a credential may have been exposed, revoke it' and the status page speaks of 'potential exposure' of credentials 'including those associated with Microsoft, Google and Okta'. The line drops the hedge, so a team… | applied: "possibly exposed" in the change line | now: "Also revoke possibly exposed Google, Okta and other identity-provider credentials and replace Foxit eSign API keys; Foxit says the incident is not yet fully contained."
- 5. F3 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5: The post-mortem names two cases: 'only in two cases. If a workflow log has any of the markers ... rotate every secret that job had access to. If you ran `v10.5.6` or `main` with `-code` in the window, rotate any secrets that were in that m… | applied: Triage limits the log condition to the Actions | now: "For the Actions, ProjectDiscovery limits rotation to logs showing its hex dumps ("
- 6. F3 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5: StepSecurity, the bullet's only citation, gives 06:55 ('If you synced `main` between 04:14 and 06:55'; table 'nuclei-templates main 04:14 to 06:55'). 06:54 is ProjectDiscovery's figure. Fix: add the post-mortem citation to the bullet and k… | applied: Detection line also cites the post-mortem, which gives 06:54 | now: "File system: v10.5.6 templates, or `main` synced 04:14 to 06:54 UTC on 1 January, in template directories, CI caches and container images ("
- 7. F8 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors: (low confidence) Decision: which build an iOS 26 iPhone needs. No iOS 26 fix for the kit's main flaw exists on iPhone: Apple's 26.7.4 page is iPadOS only ('About the security content of iPadOS 26.7.4') and Report URI gives 'iPadOS 26.7.4 f… | applied: summary states 26.7.4 for iPadOS 26 and latest release for older hardware | now: "…unpatched iPhones through websites. Ohey reports a second server using CVE-2026-112615 and older iOS routed to Coruna or DarkSword. Update to 27.3.1 or later (iPadOS 26: 26.7.4), older hardware to its latest release."

## Notes from the main agent

None.
