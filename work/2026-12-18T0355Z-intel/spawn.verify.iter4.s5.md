# Brief verify.iter4.s5: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter4.s5.yaml. Write verification.iter4.s5.claims.yaml, verification.iter4.s5.findings.yaml and verification.iter4.s5.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter4.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter4.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields body)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, sources)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:32:56Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 24 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 131 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 13 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 16. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: In SSA-135195 (https://cert-portal.siemens.com/productcert/html/ssa-135195.html) the Mitigations list is nested per CVE: the 'restrict access to affected IIS web applications to trusted networks and hosts' bullet sits under CVE-2026-105519… | applied: NemesIIS Siemens SSA-135195 mitigations split per CVE: web-application restriction for CVE-2026-105519 and CVE-2026-142748, rotation and HTTP/2-3 for CVE-2026-145705.
- 20. F3 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: (low confidence) The cached EUVD body printed 'EPSS: 0.32', but a fresh read of https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431 this iteration prints 'EPSS: 0.81' (FIRST's API gives 0.0081 for 2026-12-17). EPSS is a daily-moving… | applied: FileMaker epss set to null, no cited page states a score.
- 21. F11 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: advisory: the section also states that the revision adds the 10.19 branch to the affected ArubaOS-CX list (10.19.0002 and below; the page's Affected Products list now carries it), a scope change for 10.19 users that the record summary omit… | applied: nginx record summary adds the ArubaOS-CX 10.19 branch to the affected list; amended with the summary file.

## Notes from the main agent

- SIG Geneva: SIG's own notice (ww2.sig-ge.ch/vol-donnees) prints no date; its source date is the day it was read (2026-12-18). The Keystone-ATS relay via bluewin and 20 Minutes carry SIG's 2026-12-17 statement.
- Barracuda and Drupal (internal records): the KEV source is CISA's 2026-12-17 alert page "CISA Adds Three Known Exploited Vulnerabilities to Catalog", which lists the Barracuda, Drupal and PingAM CVE lines. PingAM and FileMaker keep the KEV feed JSON as source because their quotes come from its shortDescription row.
- Mitel: the revised advisory page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2; the section says so neutrally.
- Zimbra: the CVE record (updated 2026-12-10) lists 10.1.16 to 10.1.21 as affected; Rapid7 confirmed CVE-2026-93645 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23.
- Redis, HashiCorp, FortiWeb: living pages; dates in prose are update dates, source dates stay the first publication dates.
