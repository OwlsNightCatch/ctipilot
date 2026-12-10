# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-10T0355Z-intel/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter1.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated.md
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter1.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields body, sources, techniques)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, entities, sources, body)
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, title)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:10:18Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 129 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 114 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 14 source date(s) match the publication date their page marks; 21 page(s) mark none; 6 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Apereo CAS (2026-09-11 entry, rewritten to current state): the CrowdStrike post's `extract` cache is truncated near 9.7K characters. The passages on cases 2 and 3 (TOTP seed count, re-exploitation, recommendations) are only in the raw cached body `a7f7d3ce218ca63d.html.txt`: grep that file before calling a CrowdStrike quote or number unsupported. Priority `critical` follows v4.95 though CrowdStrike calls the vector "likely": check the entry words the first-exploit attribution as likely, not observed.
- Synology DSM (2026-11-22 entry): the exploitation report is one owner's account relayed by Tom's Hardware; the Reddit post itself is unreadable (JavaScript challenge). Check the entry never states more than "reported by one owner" and that the vendor advisory is cited only for versions and fix, not for exploitation. Not in KEV on 2026-12-10.
- ARTEX (2026-10-22 entry): the NYT article is unreadable (CAPTCHA); the claim is cited only through Gulf News and The Next Web. SpyCloud Labs page prints 2026-12-03.
- Publica (2026-10-09 entry): the Federal Council answer 26.8086 is cited via the Parliament OData record (the Curia Vista page is a JavaScript shell); the main analysis was already over its word bound before this fire and was not grown.
- CODESYS (2026-12-01 entry): the Schneider SEVD PDF is deliberately not cited (page 1 undecodable, no printed date); product list comes from VIVAVIS and the Limes changelog.
- Java4Shell (2026-11-18 entry): Broadcom advisory 39635 carries per-product revision dates in its update log; the page names no fixed build and no exploitation.
- Run record: `fetch_failures` rows are failures after every transport; the 6 borderline-drop lines and the KEV dispositions are in the notes.
