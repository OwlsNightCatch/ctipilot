# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-25T0355Z-intel/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter1.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned.md
  - entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T04:32:19Z):
  - PASS quote-literal: 18 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 4 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 35 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 13 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 9 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Page dates the metadata lacks: Samba CVE page carries no date (The Hacker News of 2026-12-24 dates Samba's fix releases to 2026-12-10); PaperCut notice prints "Last updated December 24, 2026"; CleverReach notice prints "Stand: 24.12.2026"; BACS holiday page prints "Veröffentlicht am 24. Dezember 2026"; SEPPmail status page prints 2026-12-23 and an update of 24.12. 13:00.
- The MSRC advisory page is read through the MSRC API: `fetch_source.py --run 2026-12-25T0355Z-intel cached https://msrc.microsoft.com/update-guide/vulnerability/ADV260003`.
