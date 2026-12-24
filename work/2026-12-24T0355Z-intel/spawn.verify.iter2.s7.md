# Brief verify.iter2.s7: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-24T0355Z-intel/scope.iter2.s7.yaml. Write verification.iter2.s7.claims.yaml, verification.iter2.s7.findings.yaml and verification.iter2.s7.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter2.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter2.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields actions, body, cves, entities, evidence, immediate_action, sources, summary, techniques)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:07:35Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 127 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 30 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 56. F3 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials: Headline says SyncPress hides fake plugins on about 1,000 WordPress sites 'to serve ClickFix lures and card skimmers'. Netskope puts the skimmers on separate e-commerce sites that only 'seem connected' by shared infrastructure ('These e-co… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 57. F3 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials: Summary drops the hedge: Netskope says the infrastructure 'seems connected to skimmers on separate e-commerce sites' and that the operators 'seem to pursue' skimming. Fix: 'and skimmers on separate shops that appear linked target shoppers'. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 58. F3 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials: The campaign:syncpress registry summary (shown on the entity page) repeats the unhedged 'linked skimmers'; Netskope says only 'seems connected'. Fix the hedge in the registry record too. | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 59. F3 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials: Title states flatly that the sites were compromised with admin credentials. Netskope only assesses it: 'The evidence points to automated use of valid admin credentials' (the summary and body keep 'it assesses'). Fix: hedge ('apparently wit… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 60. F3 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials: Netskope says 'New versions reached sites in scripted runs on December 14 and 21'. The entry says 'the plugins ... reached sites in scripted runs on 14 and 21 December', which turns version pushes into the install dates and clashes with 's… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 67. F8 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials: Netskope says 'The site admin phishing campaign dates from late 2025, about a year before the plugin campaign' and that a compromise 'can involve a credential stolen months or years earlier'. The entry presents the admin phishing undated b… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 78. F14 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: "Two cases" is the number of cases ReversingLabs examined, not the number of deployments: ReversingLabs says Huntress described deployments "in several of the incidents it was investigating" and Huntress (cited by this entry) writes "Acros… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 79. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The MSRC record's table (fetched fresh) gives a different 4.8.1 fixed build for Windows 11 26H2: "Windows 11 version 26H2 | KB5137299 ... AND 4.8.10011.0". A 26H2 host above 4.8.9366.0 but below 4.8.10011.0 would pass this check while unpa… | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 83. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Out of MSRC's FAQ context, "need nothing further" reads against the entry's own instruction to check and rotate keys on exposed hosts. Suggest "need no further update step for this correction". | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim
- 84. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: This is a state as of Huntress's 11 December update (count "As of December 11 at 22:31 UTC"), not an event of that day; write "as of 2026-12-11". | applied: fixed as the finding proposed, passage re-read where the fix reverses or narrows a claim

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
