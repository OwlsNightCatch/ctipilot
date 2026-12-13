# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T0356Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-13T0356Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-13T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-13T0356Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T0356Z-intel --diff --out work/2026-12-13T0356Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields actions, body, entities, evidence, headline, sources, sourcing_note, summary, tags, techniques)
- Run record: runs/2026-12-13/2026-12-13T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-13T0356Z-intel --pre-verify at 2026-12-13T04:40:12Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 21 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 13 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-13T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-13T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The Sophos page's JSON-LD datePublished is 2026-12-09 and its body opens the log with 'December 9: Initial release'; the Weaxor passage sits in a 'December 11 21:06 UTC' in-place update. The citation label and the sources[] record carry 20… | applied: NemesIIS entry: Sophos cited as 2026-12-09 (inline label and sources[] date); the prose says the ransomware telemetry came in the post's 2026-12-11 update. Page re-read: JSON-LD datePublished 2026-12-09, Weaxor passage under the December 1…
- 2. F4 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The entry's own Hudson Rock source reports the same operator workspace with the same figures: '594 distinct application endpoints were marked successful, spanning 532 host identifiers', '576 endpoints across 514 distinct host identifiers w… | applied: NemesIIS: the no-second-vendor claim replaced by "Hudson Rock reports from the same workspace, no victim has confirmed them"; the Hudson Rock second-post paragraph now says it is the same workspace SOCRadar describes. Hudson Rock page re-r…
- 3. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: SOCRadar's page gives the per-country figures as loader endpoints, not servers: 'loaders were in place on 532 hosts across 594 host and port endpoints' and 'The United States had the most loader endpoints (155), followed by Iran (73), Chin… | applied: NemesIIS: per-country figures labelled loader endpoints (SOCRadar page re-read).
- 13. F4 2026-12-13/french-treasury-directorate-breached-through-a-recent: The communiqué says only 'une récente faille critique liée à un applicatif Microsoft' (a Microsoft application) and Challenges adds 'qui ne précise pas de quel logiciel il s'agit'. No cited page says the application is a server or that it… | applied: Treasury Exposure: "runs Microsoft applications".
- 14. F4 2026-12-13/french-treasury-directorate-breached-through-a-recent: Same unsupported narrowing: neither the communiqué ('applicatif Microsoft') nor the Challenges/AFP report says the affected application is a server or internet-exposed, so 'the application servers you expose' is not what the pages state. R… | applied: Treasury Defender takeaway: "the Microsoft applications you run".
- 15. F11 2026-12-13/french-treasury-directorate-breached-through-a-recent: Composition rationale in reader-facing text: the sentence narrates what the takeaway leaves out ('It' has no clear antecedent) and repeats the Exposure line's 'names neither product nor CVE'. Delete it. | applied: Treasury: the composition sentence deleted.
- 16. F13 2026-12-13/french-treasury-directorate-breached-through-a-recent: (low confidence) references[] ties the Treasury intrusion to the two IIS CVE entries, but the communiqué and the Challenges/AFP report name no product or CVE, and the body says so; only timing (flaws published 2026-12-08 and 2026-12-10, in… | applied: Treasury: references[] emptied; no cited page links the intrusion to the two IIS flaws.

## Notes from the main agent

- Fix round 1 changed: the Sophos citation date (2026-12-09 page, ransomware paragraph in its 2026-12-11 update), the SOCRadar and Hudson Rock same-workspace wording, ICI attribution in the Booba entry, the IIS authorization condition (Microsoft revision 2.1 of 2026-12-12 on the MSRC page and the MSRC customer guidance), the 0patch chain, the Czech record summary and the Treasury Exposure and takeaway wording and references.
- Finding 7 of iteration 1 (separate entry for the RESE case) was declined with a rebuttal in remediation.iter1.txt.
