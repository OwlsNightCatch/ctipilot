# Brief verify.iter3.s7: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s7.yaml. Write verification.iter3.s7.claims.yaml, verification.iter3.s7.findings.yaml and verification.iter3.s7.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s7` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md (correction, fields actions, body, summary, title)
  - entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md (correction, fields body, headline, sources, summary)
  - entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md (correction, fields body, sourcing_note)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields headline, sources, sourcing_note, summary, title, body)
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md (update, fields actions, body, headline, immediate_action, summary)
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md (update, fields body, cves)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-20-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T1406Z-audit --pre-verify at 2026-12-20T17:40:28Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 27 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 261 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 145 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 26 page(s) mark none; 6 not in the cache
  - summary: 79 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T1406Z-audit/verification.iter2*.findings.yaml and work/2026-12-20T1406Z-audit/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 11. F3 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: The Hacker News (https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html) says in its original text that 'The Debian tracker shows the fix in the unstable branch and in a trixie security update, while its bookworm packages… | applied: body and section now say Debian 13 had the fix in a trixie security update at first report and Debian 12's 6.1.195-1 was released since; record summary restated
- 30. F8 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: The only change Barracuda's revision declares is 'Updated December 18, 2026, at 5:00 pm EST: Indicators of compromise (IOCs) have been added', with 'To support threat hunting, we are sharing the following indicators of compromise' and a ta… | applied: Detection adds a check of web-interface access and perimeter logs against the indicators Barracuda added on 2026-12-18
- 32. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) The body clause (and the Exposure and Detection clauses beside it) states the advisory's current wording under the publication label 2026-12-16 without naming the revision or the read day, while the new 2026-12-20 section… | applied: body clause names the advisory as updated on 2026-12-18
- 43. F11 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce: The correction section (and the record summary: "without the finer details earlier attributed to it") narrates an edit without naming the statement withdrawn, so a reader learns nothing current. State the current fact only, or name what wa… | applied: section and record summary state the limit: the write-up does not itemise account, cookie, session or nonce requirements, a lab image or execution privileges
- 44. F11 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce: "leads the title" is composition rationale in a reader-facing sourcing_note; provenance only is wanted (who scored what, and the Patchstack exploitation date). | applied: sourcing_note drops 'and leads the title'
- 58. F3 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule: (low confidence) The sentence predates this fire apart from its hedges. Check Point's TL;DR says the C2 'consists of compromised Roundcube and WordPress servers hosting RelayShell', but its IOC block headed 'SecurityPDF Website & Troy C2'… | applied: RelayShell relay layer scoped; reasoning restated in Check Point's words (abusing legitimate web infrastructure blends into normal traffic)
- 61. F3 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: The N-able Hotfix 4 page carries the build, the 2026-09-06 date and CVE-2026-86218 'a critical-CVSS-rated vulnerability that could allow for pre-authenticated remote code execution ... responsibly disclosed by a third party'. It does not s… | applied: Hotfix 4 cited for CVE-2026-86218 only; zero-day and unrelated wording attributed to Jason Murphy via Huntress
- 63. F11 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: Two small points on the 2026-12-20T15:34:08Z correction. (1) The section's last sentence ('Huntress says an attacker with control of N-central can push new scripts and jobs to many or all managed endpoints') is a delta of the body (every e… | applied: edit narration dropped; the many-or-all endpoints sentence cited to Huntress and stated in the record summary

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.
