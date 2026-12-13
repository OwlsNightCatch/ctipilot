# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T0356Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-13T0356Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-13T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-13T0356Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T0356Z-intel --diff --out work/2026-12-13T0356Z-intel/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, sources, sourcing_note, summary)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-13/2026-12-13T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-13T0356Z-intel --pre-verify at 2026-12-13T04:30:17Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 13 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 13 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 64 pass · 4 warn · 2 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Dates the gate cannot parse: the SÚKL page prints its outage in Czech ("11. prosince 2026"); the Czech entry says eRecept went offline "in the night to 2026-12-12, from 22:00 until 06:00", meaning the night of 11 to 12 December. The Bercy communiqué is a French page: it prints "dans la nuit du 9 au 10 décembre" and the entry says "in the night of 9 to 10 December 2026"; its own date line reads 11 December and the press site lists it on 12 December (source date 2026-12-12, the body says "dated 2026-12-11").
- Unit 42's NemesIIS page is dated 2026-12-11 and its ransomware paragraph was added on 2026-12-12 (the page says so in its own update line); the NemesIIS section says "added to its brief on 2026-12-12" and cites the page at 2026-12-11.
- The Czech entry's first primary is now Lupa.cz because the earlier primary (a DIA notice) answers HTTP 404; BleepingComputer is cited in the first body paragraph for the DIA announcement it quotes.
