# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions.md
  - entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, cves, body)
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

- 3. F8 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: The vendor names the target version: "auf Version 15.1.2 zu aktualisieren, am besten direkt auf den Hotfix 15.1.2.1". Both places drop "15.1.2.1", which SEPPmail's revision history (https://docs.seppmail.com/en/20_revision-history.html) li… | applied: 15.1.2.1 named in takeaway and action, marked already released and not the GINA hotfix; revision history added as source
- 5. F10 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Ubuntu's page (last updated 25 December) now lists linux-hwe-5.15 on 20.04 "Fixed in 5.15.0-217.227~20.04.1 (Fix available with Ubuntu Pro)", 22.04 linux-gke "Fixed in 5.15.0-1123.129", linux-azure-fde "Fixed in 5.15.0-1130.139", and 16.04… | applied: update record on the NFS2ROOT entry: 20.04 HWE, linux-gke, linux-azure-fde and 16.04 fixed; action and cves[].fixed moved; run-note drop line removed
- 8. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: The line leaves out SEPPmail.cloud, where the body says exploitation happened. The vendor's own sentence for cloud customers, "There is no acute risk for cloud customers" (status page, 24 December), appears nowhere in the entry, so a cloud… | applied: SEPPmail.cloud sentence added to Exposure
- 17. F6 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: TSM Solutions published its own press release, "Cyberangriff auf dbmilch: TSM reagiert rasch nach unbefugtem Zugriff, System wieder in Betrieb", Bern, 23 December 2026: https://www.tsmsolutions.ch/wp-content/uploads/2026/12/TSM_Pressemitte… | applied: TSM press release added as primary (text read via WebFetch and pdftotext), Schweizer Bauer corroborating
- 18. F8 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: The victim's release names the system: "Am 15. Dezember 2026 stellte TSM einen Cyberangriff auf das sogenannte Legacy-System von dbmilch fest", the attackers reached the database "über das betroffene System", and the Legacy-System was rebu… | applied: legacy system named as the route; sourcing note corrected
- 19. F3 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: Neither Schweizer Bauer nor TSM's release mentions logging or says activity logging was absent. They say an outflow cannot be ruled out "aufgrund der vorhandenen Zugriffsmöglichkeiten und der eingeschränkten Nachvollziehbarkeit der Aktivit… | applied: activity-logging claim removed; limited traceability wording used
- 23. F11 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions: Composition rationale in reader-facing text. State the fact: "The Federal Office for Agriculture is TSM's main client." | applied: "It matters here" sentence replaced by the fact

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
