# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md (update, fields actions, body, cves, headline, priority, sourcing_note, summary)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields actions, body, evidence, headline, summary)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note, summary)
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

- 31. F11 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: Composition rationale and a status-tag name ('patch-available' vs 'exploited', the cves[] status vocabulary) in reader-facing prose; the reader-facing fact is already carried by the preceding sentence ('No other source corroborates the act… | applied: NetScaler section: cut the composition clause.
- 32. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: The list is missing a separator after '2026-12-12' (the iteration-2 edit replaced '2026-12-08 and' with '2026-12-12'), so two findings run together; the bulletin gives them as separate items (release-signing review 4 to 12 December; reposi… | applied: HashiCorp: comma inserted.

## Notes from the main agent

- The CISA KEV feed gives CVE-2026-20316 dateAdded 2026-07-29 and CVE-2026-20079 dateAdded 2026-09-09; the FMC entry's source label for the feed stays 2026-09-09 (the feed's page date), and the CVE-2026-20316 clause now states the addition date in its own words. The Cisco authbypass advisory's revision table dates v2.1 and v2.2 2026-JUL-31, v2.3 and v2.4 2026-AUG-05 and v2.5 and v2.6 2026-SEP-16.
- The TYPO3 EXT-SA-2026-054 page names the setting `enableGeneratorPhp` in its last sentence on the affected configuration (read fresh).
- The ONLYOFFICE EUVD record reads "updated Dec 16, 2026" on a fresh read; the entry anchors its living-record clauses on the 2026-12-15 update and keeps the 2026-12-07 label.
- The BTEE entry is now `notable` (an actor, an extortion demand and a shared-hosting mechanism, with Swiss public-sector data claimed). The DrayTek repository's commit history lists its initial public release commit under 30 November 2026.
- Entity keys were added to the ONLYOFFICE, DrayTek and Oracle entries (the registry records exist). The Brotli entry's cves[] affected and fixed fields now carry the Schneider Electric and Oracle products of this fire's update.
- verify_in_this_iteration: confirm the wastewater entry's title, headline, summary and body say attacks began months before the warning and that the damage is the manager's estimate, and that the FMC summary was cut to the current state.
