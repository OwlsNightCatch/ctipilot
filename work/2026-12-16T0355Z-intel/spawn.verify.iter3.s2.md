# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:37:11Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 107 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 160 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 7. F3 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: The matrix labels third-party rows by library (Third Party (jackson-databind), Core (Kotlin), Infrastructure (Linux Kernel), Security (Apache Tomcat)), and that holds for 16 of the 19 rows. Three carry no such marker on https://www.oracle.… | applied: Oracle: "mostly third-party components", with the BI Enterprise Edition, ASAP and Network Analytics Data Director rows labelled only Security; Oracle product entity keys added.
- 21. F16 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: (low confidence) routine is the tier for an incident with no access vector, no actor and no behaviour beyond its impact; this entry names an actor (Ven0m), an extortion demand (CHF 2,500) and a shared-developer-hosting mechanism, and Frenc… | applied: BTEE priority raised from routine to notable: it names an actor, an extortion demand and a shared-hosting mechanism, with Swiss public-sector data claimed.
- 22. F11 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: (low confidence) the FrenchBreaches page paraphrases the release ('Dans un communiqué de presse daté du 14 décembre 2026, BTEE SA confirme ...') and quotes only the CEO once; it does not reproduce the statement. 'reporting' fits the page b… | applied: BTEE publisher and sourcing_note say "reporting" instead of "reproducing".

## Notes from the main agent

- The CISA KEV feed gives CVE-2026-20316 dateAdded 2026-07-29 and CVE-2026-20079 dateAdded 2026-09-09; the FMC entry's source label for the feed stays 2026-09-09 (the feed's page date), and the CVE-2026-20316 clause now states the addition date in its own words. The Cisco authbypass advisory's revision table dates v2.1 and v2.2 2026-JUL-31, v2.3 and v2.4 2026-AUG-05 and v2.5 and v2.6 2026-SEP-16.
- The TYPO3 EXT-SA-2026-054 page names the setting `enableGeneratorPhp` in its last sentence on the affected configuration (read fresh).
- The ONLYOFFICE EUVD record reads "updated Dec 16, 2026" on a fresh read; the entry anchors its living-record clauses on the 2026-12-15 update and keeps the 2026-12-07 label.
- The BTEE entry is now `notable` (an actor, an extortion demand and a shared-hosting mechanism, with Swiss public-sector data claimed). The DrayTek repository's commit history lists its initial public release commit under 30 November 2026.
- Entity keys were added to the ONLYOFFICE, DrayTek and Oracle entries (the registry records exist). The Brotli entry's cves[] affected and fixed fields now carry the Schneider Electric and Oracle products of this fire's update.
- verify_in_this_iteration: confirm the wastewater entry's title, headline, summary and body say attacks began months before the warning and that the damage is the manager's estimate, and that the FMC summary was cut to the current state.
