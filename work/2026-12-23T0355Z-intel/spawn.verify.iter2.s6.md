# Brief verify.iter2.s6: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter2.s6.yaml. Write verification.iter2.s6.claims.yaml, verification.iter2.s6.findings.yaml and verification.iter2.s6.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter2.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter2.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md (update internal, fields cves, evidence, sources, sourcing_note)
  - entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md (update, fields actions, body, confidence, cves, evidence, sources, sourcing_note, summary, verification)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T04:55:10Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 57 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 20 source date(s) match the publication date their page marks; 17 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 27. F9 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated: This run adds status cisa-kev, a CISA KEV source dated 2026-12-22 and a KEV evidence quote (KEV catalogue: added 2026-12-22), but the reader-facing sourcing note still tells the reader CISA does not list the flaw and that exploitation is o… | applied: sourcing note states the KEV listing
- 28. F8 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated: Pre-dates this run, but the record names cves. KB3241765 (cached copy) also lists Zurich 'Patch 12b W46 and later', Australia 'Patch 7m W46 and later', 'Patch 8m and later' and 'Patch 9m', and Brazil 'Patch 3 and later' as carrying the fix… | applied: fixed field points at the KB table
- 58. F3 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: ENISA EUVD (and the CNA record) say "A remote attacker could register an attacker-controlled FIDO2 authenticator"; the entry states it flat as "lets"/"can" on title, headline, summary and first body sentence, and the headline adds "anyone"… | applied: could let
- 59. F4 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: Neither cited page names any mitigation or says no patch exists (EUVD gives only description, score and affected ranges "9.0.7.5 ≤9.0.9.10; (SaaS) ≤2026-12-14"; the vendor page is "Login required"). The closed upper bounds point to a fix e… | applied: status enisa-critical
- 60. F8 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The page says "both on-premise and SaaS deployments" and lists SaaS up to 2026-12-14, but the Exposure line names on-premise only. SaaS tenants were exposed until then and, by the entry's own point that an enrolled key survives a patch, ne… | applied: SaaS added to exposure and takeaway
- 61. F12 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: No independent observer: CAREL says "This vulnerability was identified internally by CAREL ... The disclosure has been coordinated with CSIRT Italia", the CSIRT Italia alert is coordinated "in collaborazione con il vendor", and CERT-FR cit… | applied: single-source, one assessor
- 62. F9 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: Superseded by the CAREL advisory this fire added: "How to verify if the product is affected ... Check the exact model and the installed software version of the supervisor, including the hotfix identifier for boss mini, in its web interface… | applied: version check cited to CAREL
- 63. F8 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: The advisory orders: "preserve the evidence, restrict network access ... contact psirt@carel.com", then export the plant configuration and diagnostic log and take a full backup BEFORE the factory reset. The entry drops all of it, so a read… | applied: preserve, export and post-update check added
- 66. F11 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The login page shows no date, so the 2026-12-22 on its record is not the page's own. Its public page title, visible despite the login, does carry vendor confirmation: "Q009697 - WAM: WebAuthn credential management API accessible without au… | declined: vendor page removed from sources instead; the record is cited alone
- 67. F11 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The Detection line names the same event twice; keep "FIDO2 authenticator-registration events". | applied: one event named

## Notes from the main agent

- The Proxmox entry was rebuilt around the whole advisory batch (path renamed to proxmox-ve-advisories-of-december-pam-login-ticket-flaw). The thread's anchor pages are cached as raw HTML (.html.txt); their extracts show only the first posts.
