# Brief verify.iter5: cold-reader verification, iteration 5, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T0356Z-intel
- Iteration: 5, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-13T0356Z-intel/scope.iter5.yaml. Write verification.iter5.claims.yaml, verification.iter5.findings.yaml and verification.iter5.notes.yaml under work/2026-12-13T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-13T0356Z-intel iter5` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
- Run record: runs/2026-12-13/2026-12-13T0356Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
- Gate result (check_run.py 2026-12-13T0356Z-intel --pre-verify at 2026-12-13T05:02:58Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 26 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 14 source date(s) match the publication date their page marks; 1 page(s) mark none
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-13T0356Z-intel/verification.iter4*.findings.yaml and work/2026-12-13T0356Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: (pre-existing body sentence, first paragraph) the ThreatDown page (cached extract and a fresh read) says only 'Our team has no forensic access to the plant's systems' and 'No indicators point to a nation-state actor'; it never says ThreatD… | applied: Booba first paragraph: "found no evidence that water operations were disrupted" dropped, the ThreatDown page says only that it had no forensic access and that no indicator points to a nation-state actor (page re-read, no "disrupt" on it).
- 2. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The cited SOCRadar page prints a visible revision label ('Updated Dec 12, 2026'; article date_modified 2026-12-12) and says 'The first version of this post counted 83 hosts with webshells at 65 organizations; the updated count is 92 hosts… | applied: NemesIIS: the SOCRadar webshell counts are dated as the post's update of 2026-12-12 with files written through 2026-12-11 (cached page: date_modified 2026-12-12, "The first version of this post counted 83 hosts").
- 3. F11 2026-12-13/french-treasury-directorate-breached-through-a-recent: The Exposure line restates the headline ('breached via a recent critical Microsoft flaw; product and CVE not named') and adds only the broad inference that any administration running Microsoft applications is in scope, which no cited page… | applied: Treasury Exposure line reduced to what the communiqué supports: neither product nor CVE named, no exposure narrowing possible.

## Notes from the main agent

None.
