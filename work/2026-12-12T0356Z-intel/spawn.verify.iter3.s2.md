# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
  - entries/2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields title, summary, regions, sectors, entities, sources, sourcing_note)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update, fields summary, immediate_action, actions, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:14:25Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 16 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter2*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 8. F3 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center: The single citation ending this sentence is the Daily Security Review page, which says only 'The flaw sits in the bundled Issue Collector plugin. A filter swaps old jQuery URLs, but a double URL-decode lets traversal sequences escape the w… | applied: CCB cite placed after the CCB clause, Daily Security Review keeps the double-decode clause.
- 9. F3 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith: Microsoft says both layers are configurable ('Both layers are configurable and designed to support multiple implementations') and describes RSA_AES (type 48) and the XOR scheme (type 20785) only for 'the samples we analyzed'. The entry sta… | applied: "in the samples Microsoft analysed" and "both layers being configurable" added.
- 10. F4 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith: No cited page says the FrostyStash processes come from one assembly. Microsoft lists separate SHA-256 hashes per component ('2af7b5... (bridge component), dfd5cb... (network component), and e1d16f...') and Google describes distinct STOCKST… | applied: "from one .NET assembly" dropped from Detection.
- 11. F14 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith: Google's earlier report (https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering, 2026-06-25) carries a section 'K1MORPHER String Obfuscation' ('Analysis of K1MORPHER shows the ability to perform run… | applied: exclusivity limited to ShadowWraith and Storm-2453, the note says Google described the obfuscator as K1MORPHER.
- 19. F11 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap: The reader-facing record summary still narrates the entry's own title edit ('The entry's title now describes...'), which iteration 1 finding 41 asked to leave to the fields declaration (check 10d: an editorial trim is declared through `fie… | applied: the title-edit sentence dropped from the record summary.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The Magnolia entry now cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36).
