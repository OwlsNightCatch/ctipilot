# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, evidence, sources, sourcing_note, body)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields body, summary)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, summary)
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques, verification)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:17:38Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) SecurityWeek says only 'The attacks continued with restriction bypass and OS command execution, followed by reconnaissance and the delivery of a Rust-compiled loader'; the page has no 'child process' (grep finds none) and… | applied: Vite Detection now says SecurityWeek's account adds OS command execution and the delivery of a Rust-compiled loader (the page's own terms).
- 3. F11 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: The summary's double 'to' reads as a date range the dating points at, not as a period. Lupovis's timeline bullet is '15 Nov to 9 Dec: First exploitation on our sensors', so 'to the period 15 November to 9 December' (as the body words it) i… | applied: Vite summary reads "to the period 15 November to 9 December".
- 11. F3 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign: (low confidence) Huntress: 'We assess with moderate-to-high confidence that Hostile Harbor is a new variant or customized version of RedLogin', and elsewhere 'it may overlap with RedLogin'. The summary keeps 'assesses' but drops the confid… | applied: Hostile Harbor summary restores "with moderate-to-high confidence".
- 12. F4 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign: (low confidence) T1556.006 is Modify Authentication Process: Multi-Factor Authentication (disabling or altering MFA defences). Huntress's own ATT&CK table maps the authenticator enrolment to 'Account Manipulation: Device Registration (T109… | applied: Hostile Harbor techniques: T1556.006 swapped for T1098.005 (Huntress's own mapping of the authenticator enrolment; both active).

## Notes from the main agent

- Booba: the Nau.ch article (2026-12-11, Keystone-SDA) says ransomware.live listed the school on the Thursday morning and gave the Wednesday as the attack day ("Die Schule sei am Mittwoch Ziel eines Hackerangriffs geworden"); the entry states "the Wednesday before Nau.ch's article of 2026-12-11".
- DEUTZ: Microsoft's page says the updater "would periodically pull updates from a different domain" than the official deutz.com, and its IOC table says that domain "also hosts the legitimate update service". The hardening sentence was removed.
- Hostile Harbor: T1098.005 is Huntress's own mapping for the authenticator enrolment.
- verify_in_this_iteration: the DEUTZ actions[0] wording now scopes credential rotation to hosts that received the payloads.
