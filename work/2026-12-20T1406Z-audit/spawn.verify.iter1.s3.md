# Brief verify.iter1.s3: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-20T1406Z-audit/scope.iter1.s3.yaml. Write verification.iter1.s3.claims.yaml, verification.iter1.s3.findings.yaml and verification.iter1.s3.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter1.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter1.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md (correction, fields actions, body, cves, headline, immediate_action, sources, summary, title)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields actions, body, immediate_action, sources, cves)
  - entries/2026-11-26/1password-employee-github-account-backend-compromise.md (correction internal, fields event_date)
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md (improvement internal, fields body)
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md (correction, fields body, cves, evidence, sources, sourcing_note, summary)
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md (update, fields body, cves)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-20-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T1406Z-audit --pre-verify at 2026-12-20T16:36:49Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 27 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 227 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 135 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 12 page(s) mark none; 6 not in the cache
  - summary: 78 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T1406Z-audit <CVE|name|URL>`.

## Notes from the main agent

- The audit report's counts and lists come from files under `work/2026-12-20T1406Z-audit/`: the facts line and `#` lines from `python3 tools/run_record.py facts 2026-12-20T1406Z-audit`; window composition from `window-review.md`; truth verdicts from `truth-T{A..F}.yaml` (coverage: `python3 tools/claim_ledger.py 2026-12-20T1406Z-audit --truth-coverage TA` etc.); re-sweep items and their reasons from `findings.G{1,2,3}.yaml`; loop outcomes and cost per fire from `retro-digest.md` and `unconfirmed.md`; KEV rows from `kev-window.txt`; spawns and tokens from `budget.tsv`; probe states from `work/2026-12-1*T0355Z-intel/probe.json`; retro dispositions from `retros/dispositions/platform-review-k7x2.yaml` and `retros/dispositions/2026-12-20T1406Z-audit.yaml`.
- Pages this fire found gone: the watchTowr FAQ the PHP 8.5.13 entry cited (repointed to The Register) and the GitHub repository behind the DrayTek entry (`yikesoftware/draytek_drayos_dns_cname_stack_overflow`, removed). A claim that a page "no longer resolves" rests on that.
- Okta's feed (`https://www.okta.com/blog/threat-intelligence.rss`) carried two items when read on 2026-12-20; the 12-15 to 12-17 fires' `probe.json` record it as quiet with newest item 2026-12-08.
