# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-21T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-21T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-21T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-21T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-21T0355Z-intel --diff --out work/2026-12-21T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md (update, fields actions, evidence, headline, sources, sourcing_note, summary, body)
- Run record: runs/2026-12-21/2026-12-21T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - New: Quantum CatDV Server CVE-2026-156441 (notable): the vendor bulletin is the primary for the exploitation statement and the unauthorized administrator accounts, and the CVE record (EUVD) carries the fixed version, the score and the pre-auth vector; the release notes corroborate the fix (verifi…
- Gate result (check_run.py 2026-12-21T0355Z-intel --pre-verify at 2026-12-21T04:33:28Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 17 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 9 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 3 page(s) mark none; 3 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-21T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-21T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-21T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: The EUVD record carries only 'Affected products: Quantum CatDV <10.8.1' and 'Quantum CatDV Server before 10.8.1 ...'; it says nothing about public-facing instances. That detail is on Quantum's downloads page (https://www.quantum.com/en/ser… | applied: Exposure clause now cites the EUVD record for the version bound and Quantum's downloads page for the public-facing instances
- 2. F18 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: The compromise-check window starts at the public disclosure date, which no cited page gives as the start of exposure. BleepingComputer says the flaw 'was reported to Red Hat on November 12. It was publicly disclosed on December 15', the Ke… | applied: the review window is the period the realm ran a build below the fixed ones, as the body's Defender takeaway says
- 3. F11 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: The fire registered product:quantum-catdv-server (entities/registry.yaml, run record entities_added) but the entry's `entities` is empty, unlike every other recent vulnerability entry (e.g. entities: ["product:keycloak", ...]). `coverage_l… | applied: entities now carries product:quantum-catdv-server
- 4. F11 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: 'No further CVE' implies the bulletin names CVE-2026-156441. The CatDV bulletin text names no CVE at all (the CVE ids on that page belong to the PHP2Shell and StorNext items); the link to CVE-2026-156441 comes from the CVE record, which li… | applied: body and summary say the bulletin names no CVE; the CVE record lists it as a reference
- 5. F11 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: The record summary leaves out a delta the section states and cites: the attacker's account at an external identity provider 'can be easy to obtain in setups that allow users to log in using publicly available identity providers or offer se… | applied: the record summary now carries the identity-provider account delta the section states
- 6. F11 runs/2026-12-21/2026-12-21T0355Z-intel.md: Two imprecise statements in the New note. (1) Quantum's bulletin says 'unauthorized administrator user accounts'; 'unauthenticated' (PR:N, pre-auth) comes from the CVE record's CVSS vector, not the bulletin. (2) The body says only 'headed… | applied: run-record note reworded: bulletin primary for exploitation and accounts, pre-auth from the CVE record vector, date as read

## Notes from the main agent

- Iteration 1 fixes: the Valais entry no longer says the tunnel operator was affected through the provider (headline, summary, Exposure line); verify that no other surface of that entry still does. The NemesIIS section's host-inventory sentence was swapped for the web-host tells of the cited Lupovis page. The Keycloak action's review window is now "the period it ran a build below the fixed ones".
