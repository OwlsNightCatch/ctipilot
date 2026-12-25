# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/oberentfelden-utility-customer-data-copied-at-software.md
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md (update, fields actions, body, cves, evidence, headline, summary, title)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T04:52:28Z):
  - PASS quote-literal: 19 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitteilung_Cyberangriff_23122026_DE.pdf), so the verifier checks these by hand
  - PASS citation-cve: 4 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 58 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 34 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 73 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-25/oberentfelden-utility-customer-data-copied-at-software: The page says "Ändern Sie vorsorglich Ihr Passwort für das Kundenportal sowie bei anderen Diensten, sofern Sie dort dasselbe Passwort verwenden": change the customer-portal password as a precaution (whether or not it is reused), and also t… | applied: summary now says change the portal password as a precaution and the same password elsewhere
- 2. F3 2026-12-25/oberentfelden-utility-customer-data-copied-at-software: Same narrowing as the summary: the page advises changing the portal password as a precaution, plus on other services that share it, not only "passwords that are reused elsewhere". The lead also hardens the page's caution ("Seien Sie vorsic… | applied: takeaway reworded to the page's caution and precautionary password change
- 6. F11 2026-12-25/oberentfelden-utility-customer-data-copied-at-software: Unsourced speculation that gives the reader nothing to do: the notice names no provider and no other customer, and "may hear from it" does not say what would happen. Delete it, or state the relevance ground plainly (a Swiss communal utilit… | applied: speculative sentence deleted
- 7. F11 2026-12-25/oberentfelden-utility-customer-data-copied-at-software: The page says the active customers "werden baldmöglichst auch auf dem Postweg über den Vorfall und die empfohlenen Vorsichtsmassnahmen informiert" (will also be informed by post as soon as possible), so letters may not have arrived. Write… | applied: "will write"
- 24. F4 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: The main analysis's first sentence is superseded by this fire's update: title, headline, summary and section now say three flaws are exploited (sixapart.jp note of 24 December 15:00: "CVE-2026-139968 についても攻撃を観測しています"; JVN: attacks exploiti… | applied: first sentence says three flaws, two added by CISA
- 25. F3 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: This fire swapped the sentence's citation from movabletype.org mt-933 to Six Apart Japan and JVN. Neither says the Listing Framework is used by the admin panel or Data API (the JVN page never mentions a Listing Framework; the sixapart.jp p… | applied: mt-933 citation restored on the Listing Framework sentence
- 26. F3 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: PaperCut lists these as separate checks, not log searches: only the create-then-delete and rights changes are "App log entries". Unknown accounts, changes to scan actions or Site Servers, and "Plugin files you didn't install in `[install d… | applied: Detection split by data source
- 29. F8 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: The body never says which versions are affected or what a version 24 or earlier site must do; only the summary mentions that 24 and earlier get no backport. CERT-FR (cited) lists "versions 24 et antérieures", 25.0.x before 25.0.15 and 26.0… | applied: CERT-FR affected versions in Exposure; v24 upgrade path in takeaway and action
- 30. F11 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: This fire replaced "until then delete" with "or delete", which reads as an equal alternative. movabletype.org calls these "temporary mitigation steps" for those who cannot upgrade and says upgrading "is the only way to fully resolve the is… | applied: "until you can" restored
- 31. F11 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: Capital "Attacks" after a semicolon in the edited analysis sentence. Start a new sentence. | applied: sentence split
- 32. F11 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: PaperCut says "targeted exploitation of servers that can be reached from the internet". "Are the ones being exploited" drops "targeted" and reads as if every exposed server is being hit. Write "are the ones under targeted exploitation". | applied: "under targeted exploitation"

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
