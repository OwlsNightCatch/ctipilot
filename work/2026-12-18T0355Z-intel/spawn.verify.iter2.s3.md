# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username.md
  - entries/2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md (update internal, fields cves, evidence, sources, tags)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:07:15Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 125 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 11 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 13. F3 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: The CNA text (https://github.com/advisories/GHSA-7v3v-cq43-xpw8) says an attacker "can register a username that collides with a reserved identity to gain temporary, unintended elevated access", and the KEV shortDescription says the flaw "c… | applied: PingAM: title and headline say "can give elevated access".
- 14. F3 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: Same defect as the title: the KEV row (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) says the flaw "could allow an attacker to register a username matching a reserved identity and gain temporary, unin… | applied: PingAM: remaining modality statements aligned with the CNA text ("temporary, unintended").
- 15. F16 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: The entry matches the critical pattern: exploited in the wild (CISA KEV 2026-12-17, "based on evidence of active exploitation"), first reported in the window, network-reachable with no privileges or user interaction (EUVD vector AV:N/PR:N/… | applied: PingAM priority raised to critical (exploited identity infrastructure, unauthenticated, no default mitigation) with immediate_action; run-record priority note updated.
- 16. F3 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: (low confidence) The cited KEV feed says only "Apply mitigations in accordance with vendor instructions" and lists SECADV202609 in its notes; no cited page says that taking the registration journey off exposure is a mitigation, and the adv… | applied: PingAM: unsupported "take the journey off exposure" removed from actions and takeaway; both now say apply Ping's SECADV202609 remediation.
- 17. F3 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based: (low confidence) Inside IT (https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217) quotes Ti&m: "Ein allfälliger Zusammenhang zwischen den Angriffen ist Teil der laufenden forensischen Untersuchungen", which concerns the e… | applied: Ti&m: sourcing_note no longer says customers are linked to the eFJ2 question.
- 18. F3 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based: (low confidence) The page says Ti&m explained "auf Anfrage von inside-it.ch" and prints no date for the reply; its only date is the article's datePublished 2026-12-17. Write "told Inside IT, which published on 2026-12-17" or drop the date. | applied: Ti&m: "told Inside IT, which published on 2026-12-17".
- 20. F11 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based: "The transfer ground" is composition vocabulary for the relevance rationale, not reader-facing language. Say it plainly (for example "Why it matters to cantonal and federal IT: Ti&m is a supplier to six cantons for eFJ2"). | applied: Ti&m: "The transfer ground is" replaced by "Why it matters is".
- 25. F11 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: The record adds cisa-kev to the CVE status but the tags list does not carry cisa-kev, while the NemesIIS entry's tags do and 191 of 222 stored entries with a cisa-kev status carry the tag. Low severity: add the tag (declaring it in the rec… | applied: Barracuda and Drupal: cisa-kev tag added, tags declared in the records; no other touched entry lacked the tag.

## Notes from the main agent

Iteration 1 left 51 numbered findings; remediation.iter1.txt records one decision each (50 applied, #11 declined: `probe.failed` is generated by run_record.py fill as the failed plus stale-feed sources, so calif-codex belongs there). Check every applied fix against the cited passage first. Entries touched by a fix text that a class sweep finds on a sibling surface (headline, summary, immediate_action, actions[], sourcing_note, record summary and section, run-record notes) count as the same defect.
