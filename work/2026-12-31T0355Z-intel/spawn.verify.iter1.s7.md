# Brief verify.iter1.s7: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-31T0355Z-intel/scope.iter1.s7.yaml. Write verification.iter1.s7.claims.yaml, verification.iter1.s7.findings.yaml and verification.iter1.s7.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter1.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network.md
  - entries/2026-12-31/livewire-4-3-2-to-4-4-13-unauthenticated-remote-code.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter1.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader.md (update, fields body, sources)
  - entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md (update, fields actions, body)
  - entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md (update, fields sources, body)
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md (update, fields actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector has no date metadata: its text shows 30 december 2026.
- csrc.nist.gov/projects/crypto-transitions: the source date 2026-12-23 is the page's metadata date; the entry prose says the page was revised on 30 December. Check both against the page.
- "0940" flagged by the number check on the NCSC-NL entry is part of an internal entry link, not a figure from ncsc.nl.
