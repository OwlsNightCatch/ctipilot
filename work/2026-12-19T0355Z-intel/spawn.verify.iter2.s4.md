# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-19T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, sources)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:20:29Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 43 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 3 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 16. F3 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: (low confidence) The cached extract prints no date, but the page's own embedded data (work/2026-12-19T0355Z-intel/quote-bodies/ea70326a8cf87a43.html.txt) carries "field_cve_public_date":"2026-12-15T14:30:00.000Z" and per-product "Fixed" st… | applied: the page's data carries 2026-12-15 as its public date (cached page data), sourcing note says so
- 17. F4 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: (low confidence) The only page text on CVE-2026-114461 is the release-note title "Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator" and Censys's "a WebAuthn passwordless authentication bypas… | declined: the release-note title calls it an authentication bypass to 0-click account takeover, which is the basis for pre-auth, and the taxonomy has no unknown value
- 18. F18 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: (low confidence) The post-patch review clause restates the body's Detection and Defender takeaway (also Censys's wording). The v4.141 exception covers an exploited flaw's bounded compromise check; Censys states "As of December 18, 2026, no… | applied: action cut to the upgrade, the review stays in Detection and the takeaway
- 19. F11 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: The quote field repeats the Dutch original untranslated. Other entries write the English translation in quote with "(translated from Dutch)" and the source text in original. | applied: English translation in quote, marked translated from Dutch
- 26. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: ReversingLabs: 'A second search ... found 614 more DLLs from December 9 to 17. Almost all of those exploits targeted other dormant WinSxS pages, mostly logon.aspx and console.aspx pages and RD Web Access components'. The entry drops the bo… | applied: almost all of 614
- 27. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The page prints its own dateline 'Technical issues affecting systems > 10 December 2026' (article-meta, and the URL path /2026/12/10/); it is a rolling update page whose newest block reads 'Update Friday 18 December, 9am - Some council ser… | applied: Cambridge City label and source date set to its publication date 2026-12-10
- 28. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The page prints no publication date; its oldest block is 'Update Thursday 10 December - Experiencing technical issues' and the only 2026-12-17 marks are 'Update Thursday - 17 December - Systems restored' and 'Page last rev… | applied: South Cambridgeshire label set to 2026-12-10, the 17 December update named in the prose

## Notes from the main agent

- Acronis advisory pages (security-advisory.acronis.com) are client-rendered: the `.extract.txt` of a cached page is a JS shell; the readable copies are the `quote-bodies/*.jina.txt` snapshots. Link-text CVE ids on those pages are not visible to the gate.
- 1Password pages are cached as `b37218f7dddbfc57.extract.txt` (root-cause post) and `1d46e6945cb86e74.extract.txt` (technical analysis).
- Two iteration-1 findings were declined with a rebuttal in remediation.iter1.txt (#8 1Password event_date; #17 Keycloak CVE-2026-114461 auth pre-auth): check the rebuttals against the cited passages rather than re-raising them unseen.
