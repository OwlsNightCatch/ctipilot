# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-07T0356Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-07T0356Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-07T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-07T0356Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md
- Run record: runs/2026-12-07/2026-12-07T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-07T0356Z-intel --pre-verify at 2026-12-07T04:30:51Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 13 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 1 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 1 source date(s) match the publication date their page marks; 2 page(s) mark none; 2 not in the cache
  - summary: 67 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-07T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-07T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-07T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F16 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: Priority looks under-calibrated. The entry is newly disclosed (2026-12-06), Microsoft states exploitation ("Exploited: Yes", "Exploitation has been detected."), pre-auth, CVSS 9.3, no security update, mitigation-only, and its own takeaway… | declined: Rebuttal: the critical bar requires an action time-critical to the hour or day, and CVSS 9+ alone disqualifies. The May phase of CVE-2026-42897 had a mitigation published with the disclosure that every server needed applying; here the Exch…
- 2. F14 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693: (low confidence) 'only' is the entry's scope word. The Exchange Team post (and the MSRC FAQ) say "Using EM Service is the best way for your organization to mitigate this vulnerability right away" and that no security update exists yet; nei… | applied: "the mitigation is the only protection" replaced by "the mitigation is what Microsoft offers until the security update ships", which the post's no-update-yet and best-way-to-mitigate statements carry.

## Notes from the main agent

- Finding 1 of iteration 1 (Exchange priority) was declined with a rebuttal in the Deltas: judge the stated rebuttal against the cited facts (the mitigation has existed since May and applies automatically on a June 2026 or newer build), not against the May entry's phase.
- verify_in_this_iteration: Delta 8 and 9 (Ling and ARTEX): the section must not say or imply that Gambit ties Ling to the retail operator, and `tool:artex` must be gone from the entity list.
- verify_in_this_iteration: Delta 3 to 5 (ExtendThemes): every statement about which plugins poll the poisoned feeds and which plugin executed the notice must match the Wordfence page.
- ExtendThemes priority moved from notable to high (Delta 11); the run record's notes carry the new rating.
