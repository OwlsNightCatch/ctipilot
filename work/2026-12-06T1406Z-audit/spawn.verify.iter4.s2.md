# Brief verify.iter4.s2: cold-reader verification, iteration 4, role confirmation

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 4, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-06T1406Z-audit/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter4.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md (update, fields body, sources, summary, techniques)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (correction internal, fields sources, sourcing_note)
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields body, summary)
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields cves, body)
  - entries/2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig.md (improvement internal, fields evidence, sources)
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md (improvement, fields body, cves, sources, tags)
  - entries/2026-11-24/f5-big-ip-six-unauth-tmm-stack-overflows-engineering-hotfix.md (improvement internal, fields cves)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, headline, sources, summary, title, sourcing_note)
  - entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md (update, fields body, evidence, sourcing_note, summary)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, cves, headline, sourcing_note, summary, tags)
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md (correction, fields body, sources, sourcing_note, cves)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-06-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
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
