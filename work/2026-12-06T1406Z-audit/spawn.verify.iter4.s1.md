# Brief verify.iter4.s1: cold-reader verification, iteration 4, role confirmation

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 4, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-06T1406Z-audit/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter4.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md (correction, fields sources, body)
  - entries/2026-10-15/fake-watchguard-vpn-client-site-credential-capture.md (improvement internal, fields entities)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-11-17/optimjack-poisoned-vendor-scripts-skimmer-iphone-router.md (improvement internal, fields evidence)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, entities, summary)
  - entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (update, fields body, evidence, references, sourcing_note, actions)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields affected_products, body, entities, sources, summary, title, evidence)
  - entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md (update, fields affected_products, body, entities, sources)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (improvement internal, fields sources, body)
  - entries/2026-11-28/sap-github-environment-intrusion-project-granite.md (improvement internal, fields body, evidence, sources)
  - entries/2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.md (correction, fields body, title, summary)
  - entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Audit report: docs/audits/2026-12-06-quality-audit.md (yours: every checkable claim it makes about entries, records, findings files and state holds on disk, its counts match the generated facts line, check 19)
- Gate result (check_run.py 2026-12-06T1406Z-audit --pre-verify at 2026-12-06T16:43:50Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 36 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 6 page(s) mark none; 2 not in the cache
  - summary: 66 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T1406Z-audit <CVE|name|URL>`.

## Notes from the main agent

None.
