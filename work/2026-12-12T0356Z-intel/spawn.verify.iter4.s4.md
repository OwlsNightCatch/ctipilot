# Brief verify.iter4.s4: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter4.s4.yaml. Write verification.iter4.s4.claims.yaml, verification.iter4.s4.findings.yaml and verification.iter4.s4.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter4.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter4.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (update, fields title, summary, regions, sectors, entities, sources, sourcing_note)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:25:02Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 16 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter3*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 8. F4 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries: (low confidence) 20 Minuten says only that BR 'hatte Einblick in Teile der Anträge' and that 'die Unterlagen' contain the diplomatic and service passport numbers, planned entry and exit dates, mobile numbers and home addresses; it never sa… | applied: God Mode Exposure: "the applications Bayerischer Rundfunk saw parts of carry".
- 10. F11 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The three RCE flaws are CVE-2026-141111 (Gateway and AAA), CVE-2026-141112 (LB and CS) and CVE-2026-141113, which the bulletin scopes to feature datapaths (LSN/CGNAT, NAT64, tunnels, DHCP client, LLDP, SASP, HA, cluster), not to Gateway, A… | applied: NetScaler title shortened to 154 chars: "NetScaler bulletin CTX697390: four critical flaws, three with potential RCE through Gateway, AAA, load-balancing and datapath traffic (CVSS 4.0 up to 9.4)" (limit 160).

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia entry cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02). Its priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36); its title was shortened to 154 characters this iteration.
- Iteration 3 fixes to check first: Czech entry Detection and takeaway now name CVE-2026-142748; Secret Blizzard "most prominently targeted" wording; Vite mass-scanning sentence; God Mode Exposure wording; run-record contradictions note, ncsc-csh bridge_uses outcome and Coverage gaps line.
