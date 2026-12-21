# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-21T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-21T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-21T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-21T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-21T0355Z-intel --diff --out work/2026-12-21T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields evidence, sources, body)
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md (update, fields body, classification, headline, sources, sourcing_note, summary, techniques, verification)
- Run record: runs/2026-12-21/2026-12-21T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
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

- 7. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: The cited blue News (Keystone-SDA) page ties only Liddes to the provider ('Auch die Gemeinde Liddes, die denselben Dienstleister nutzt'). For the tunnel operator it gives 'keine Folgen' and only the darknet site's claim of 'mehrere weitere… | applied: confirmed against the cached blue News text (only Liddes is tied to the provider; the tunnel operator reports no consequences and its link is the actors' claim): headline, summary and Exposure line fixed
- 8. F12 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: The entry's title and lead paragraph (BTEE SA confirms an intrusion at its developer's infrastructure) still rest on BTEE's press release read only through one aggregator (FrenchBreaches 2026-12-15, whose 'Source' link points to its own bl… | applied: multi-source kept; sourcing_note says BTEE SA's press release is read only through FrenchBreaches
- 9. F8 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The new section's only detection content is last-stage (ESXi) while the cited Lupovis page's 'What should defenders look for?' lists earlier-stage behaviours a SOC with exposed IIS hosts could hunt: 'A Velociraptor service or MSI you did n… | applied: host-count sentence swapped for the web-host and edge tells from the cited Lupovis page
- 10. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Inventory of an unnamed German victim's estate changes nothing a Swiss SOC does; the cited page supports it, but it is the least decision-relevant sentence of the section (see the F8 finding for what could replace it). | applied: the host-inventory sentence is removed

## Notes from the main agent

- Iteration 1 fixes: the Valais entry no longer says the tunnel operator was affected through the provider (headline, summary, Exposure line); verify that no other surface of that entry still does. The NemesIIS section's host-inventory sentence was swapped for the web-host tells of the cited Lupovis page. The Keycloak action's review window is now "the period it ran a build below the fixed ones".
