# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-31T0355Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields actions, cves, evidence, headline, immediate_action, rule_admission, sources, summary)
  - entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md (update internal, fields cves, evidence, sources)
  - entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md (update, fields actions, body, cves, headline, priority, sources, summary, tags, techniques)
  - entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md (update, fields actions, body, classification, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, verification)
  - entries/2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code.md (update, fields actions, body, cves, sources, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py, last run in gate.log):
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector has no date metadata: its text shows 30 december 2026.
- csrc.nist.gov/projects/crypto-transitions: the source date 2026-12-23 is the page's metadata date; the entry prose says the page was revised on 30 December. Check both against the page.
- "0940" flagged by the number check on the NCSC-NL entry is part of an internal entry link, not a figure from ncsc.nl.
