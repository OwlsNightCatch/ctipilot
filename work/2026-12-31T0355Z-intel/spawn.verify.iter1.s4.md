# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-31T0355Z-intel/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter1.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be.md
  - entries/2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter1.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md (update, fields body)
  - entries/2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox.md (update, fields body, headline, priority, sources, summary, tags, techniques)
  - entries/2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements.md (update, fields actions, body, sources)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py, last run in gate.log):
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector has no date metadata: its text shows 30 december 2026.
- csrc.nist.gov/projects/crypto-transitions: the source date 2026-12-23 is the page's metadata date; the entry prose says the page was revised on 30 December. Check both against the page.
- "0940" flagged by the number check on the NCSC-NL entry is part of an internal entry link, not a figure from ncsc.nl.
