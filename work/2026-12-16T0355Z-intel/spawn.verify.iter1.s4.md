# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-16T0355Z-intel/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter1.s4` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter1.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields actions, body, evidence, headline, summary)
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md (update, fields body, entities, evidence, headline, sources, sourcing_note, summary, title, verification)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:00:12Z):
  - PASS quote-literal: 19 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 20 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 97 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 10 page(s) mark none; 5 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Page dates the metadata does not carry: the Trend Micro Japan notice (cited as 2026-12-15) shows its revision log entry 2026年12月15日 16:50 and the URL slug announces-20261215-01; the DrayTek discoverer repository (cited 2026-11-30) is dated by its "Initial public release" commit, the page itself marks no date; the ONLYOFFICE EUVD record says "Published Dec 7".
- The vCenter entry moved to critical under the v4.95 rule (exploited per the CISA KEV listing of 2026-12-15, unauthenticated, hypervisor management); its release-notes paragraph re-reads the three Broadcom release-notes pages as they stand today (9.0.2.0300 now lists the flaw, 9.1.2 and 8.0 U3m still do not).
- The NetScaler record rests on a single X post relayed by The Hacker News and deliberately leaves the flaw at patch-available; the BTEE, Trellix and DrayTek entries are reduced-confidence by design and their sourcing notes say so.
