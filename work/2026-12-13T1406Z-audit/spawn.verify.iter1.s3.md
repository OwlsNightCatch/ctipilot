# Brief verify.iter1.s3: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T1406Z-audit
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-13T1406Z-audit/scope.iter1.s3.yaml. Write verification.iter1.s3.claims.yaml, verification.iter1.s3.findings.yaml and verification.iter1.s3.notes.yaml under work/2026-12-13T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-13T1406Z-audit iter1.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T1406Z-audit --diff --out work/2026-12-13T1406Z-audit/verify.iter1.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500.md (update internal, fields cves)
  - entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md (update internal, fields cves)
  - entries/2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce.md (update internal, fields body, cves)
  - entries/2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes.md (improvement internal, fields body)
  - entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md (update internal, fields cves)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (correction, fields affected_products, body, cves, entities)
  - entries/2026-11-19/idunno-anticsrf-cve-2026-131914-exploited-no-patch-w3wp-rce.md (update internal, fields cves)
  - entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md (update, fields actions, body, evidence, headline, sources, sourcing_note, summary, verification)
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md (improvement, fields body, evidence, sources, sourcing_note)
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md (correction, fields actions, body, summary)
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md (correction, fields actions, affected_products, body, cves, entities, sources, summary, title)
- Run record: runs/2026-12-13/2026-12-13T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-13-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-13T1406Z-audit --pre-verify at 2026-12-13T16:17:59Z):
  - PASS quote-literal: 11 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 2 quote(s) not machine-checkable, no direct transport read the page (2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated: https://security-hub.ncsc.admin.ch/#/posts/13350; 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated: https://security-hub.ncsc.admin.ch/#/posts/13350), so the verifier checks these by hand
  - PASS citation-cve: 28 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 4 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 83 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 87 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 7 source date(s) match the publication date their page marks; 7 page(s) mark none; 3 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T1406Z-audit <CVE|name|URL>`.

## Notes from the main agent

- NCSC.ch hub posts (security-hub.ncsc.admin.ch/#/posts/<id>) cache no body under the citation URL: read them with `python3 tools/fetch_source.py --run 2026-12-13T1406Z-audit ncsc-csh post <id>` (post 13350 behind the Ivanti entry is cached under https://security-hub.ncsc.admin.ch/api/v1/posts/13350/details).
- Publica's `/de/dokumente/` links are PDFs without a .pdf suffix; their cached text is the `.pdf.txt` copy (`fetch_source.py --run 2026-12-13T1406Z-audit --grep '<regex>' cached <URL>`).
- The audit report's resolved false alarm on Exchange rests on the 2026-12-10 fire's verifier record, work/2026-12-10T0355Z-intel/verification.iter5.s4.findings.yaml (its summary quotes "Updated Dec 08, 2026, Version 9.0"); the live page now shows Version 10.0 of 2026-12-10.
- The report's counts are quoted from `python3 tools/run_record.py facts 2026-12-13T1406Z-audit` and its `#` lines, `work/2026-12-13T1406Z-audit/kev-window.txt`, `sweep-gaps.txt`, `budget.tsv`, `window-review.md` and `retros/dispositions/2026-12-13T1406Z-audit.yaml`. The EPSS count (25 of 84 changed-page leads) comes from the four fires' `work/<run-id>/revisions.json` (`changed[]` rows on euvd URLs whose every `added` line contains "EPSS").
- Internal KEV-tag records (no section) are bookkeeping; check that each tagged CVE is on CISA's catalogue (`python3 tools/fetch_source.py cisa-kev <CVE>`) and that the other changes each internal record declares match the entry's diff.
