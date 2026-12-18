# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - Single-source carve-outs: Ti&m (the company's statement through Inside IT, its own notice unreachable), SIG Geneva (the utility's own notice, undated, read 2026-12-18, with two press relays of its 2026-12-17 statement), Joomla Regular Labs Library (hosting-provider report plus EUVD, no vendor fix…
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

- 1. F14 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: (low confidence) The cached advisory (https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015) carries no indicator, IOC, log or detection wording (grep of the cached body and raw page), but "Mitel… | applied: Mitel Detection now says the advisory carries no indicators or log guidance, instead of the unbounded "Mitel publishes none".
- 2. F11 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: (low confidence) The three confirmed unauthenticated flaws (CVE-2026-146888, CVE-2026-146879, CVE-2026-155111) are AWV conferencing flaws, but the same body lists unauthenticated NuPoint command injections (CVE-2026-155121, CVE-2026-155120… | applied: Mitel Exposure bounded to the flaws the advisory lists ("for those flaws").

## Notes from the main agent

- SIG Geneva: SIG's own notice (ww2.sig-ge.ch/vol-donnees) prints no date; its source date is the day it was read (2026-12-18). The Keystone-ATS relay via bluewin and 20 Minutes carry SIG's 2026-12-17 statement.
- Barracuda and Drupal (internal records): the KEV source is CISA's 2026-12-17 alert page "CISA Adds Three Known Exploited Vulnerabilities to Catalog", which lists the Barracuda, Drupal and PingAM CVE lines. PingAM and FileMaker keep the KEV feed JSON as source because their quotes come from its shortDescription row.
- Mitel: the revised advisory page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2; the section says so neutrally.
- Zimbra: the CVE record (updated 2026-12-10) lists 10.1.16 to 10.1.21 as affected; Rapid7 confirmed CVE-2026-93645 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23.
- Redis, HashiCorp, FortiWeb: living pages; dates in prose are update dates, source dates stay the first publication dates.
