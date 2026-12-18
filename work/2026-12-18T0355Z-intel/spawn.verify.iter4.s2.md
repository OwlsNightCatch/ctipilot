# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md (update, fields actions, body, cves, headline, sources, sourcing_note, summary, tags, techniques)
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

- 3. F5 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: The qualifier 'introduced release unknown' is on no page the entry cites: the tracker index row reads '10.1.0–10.1.23 | No confirmed fix' and the Rapid7 part 4 post says only 'We tested all four findings on ZCS 10.1.16, 10.1.21, 10.1.22 an… | applied: Zimbra CVE-2026-93645 "introduced release unknown" qualifier dropped, no cited page carries it.
- 4. F3 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: (low confidence) Rapid7's post bounds the second half: 'Other routes to root remain wherever an attacker can reach an unpatched RCE and an applicable local escalation.' The entry drops the condition and reads as an unconditional statement.… | applied: Zimbra "other routes to root remain" restored with its condition: wherever an attacker can reach an unpatched RCE and an applicable local escalation.
- 5. F14 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based: (low confidence) The first clause is bounded to the search ('could not be found'), the second is an absolute statement about all outlets that no cited page makes: Inside IT (https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-202… | applied: Ti&m "no second outlet was found reporting it", bounded to the search.
- 6. F11 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based: The summary says Ti&m states no such data left ('Auch seien keine entsprechenden Daten abgeflossen') and two sentences later that Inside IT 'reports no ... data' (the body repeats it: 'Inside IT names no vector, actor or data.'). Read toge… | applied: Ti&m "Inside IT names no vector, actor or data category", in summary and body, instead of an unbounded negative.

## Notes from the main agent

- SIG Geneva: SIG's own notice (ww2.sig-ge.ch/vol-donnees) prints no date; its source date is the day it was read (2026-12-18). The Keystone-ATS relay via bluewin and 20 Minutes carry SIG's 2026-12-17 statement.
- Barracuda and Drupal (internal records): the KEV source is CISA's 2026-12-17 alert page "CISA Adds Three Known Exploited Vulnerabilities to Catalog", which lists the Barracuda, Drupal and PingAM CVE lines. PingAM and FileMaker keep the KEV feed JSON as source because their quotes come from its shortDescription row.
- Mitel: the revised advisory page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2; the section says so neutrally.
- Zimbra: the CVE record (updated 2026-12-10) lists 10.1.16 to 10.1.21 as affected; Rapid7 confirmed CVE-2026-93645 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23.
- Redis, HashiCorp, FortiWeb: living pages; dates in prose are update dates, source dates stay the first publication dates.
