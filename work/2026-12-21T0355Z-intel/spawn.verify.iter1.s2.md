# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-21T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-21T0355Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-21T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-21T0355Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-21T0355Z-intel --diff --out work/2026-12-21T0355Z-intel/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields evidence, sources, body)
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md (update, fields body, classification, headline, sources, sourcing_note, summary, techniques, verification)
- Run record: runs/2026-12-21/2026-12-21T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-21T0355Z-intel --pre-verify at 2026-12-21T04:23:36Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 17 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 9 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 3 page(s) mark none; 3 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-21T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- The Quantum CatDV bulletins page prints only "December 2026" with no day: the entry cites it as read on 2026-12-21 and says so in the body. Do not file the date as an error.
- The NemesIIS update is section-only on purpose: its main analysis sits at the 550-word bound and the Lupovis delta supersedes nothing in it (v4.65). The MSRC primary was re-read this fire (exploited yes, CVSS 9.8, last revised 2026-12-09), consistent with the entry.
- The Valais entry moved to multi-source and B/2 because Keystone-SDA relays first-hand statements of the commune of Liddes and the tunnel operator; Keystone-SDA text on blue News and Le Temps is one wire. Ven0m's counts and the BTEE/JM Contactless link are attributed to the actors in the text.
