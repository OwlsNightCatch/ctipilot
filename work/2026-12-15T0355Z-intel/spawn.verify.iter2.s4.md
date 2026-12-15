# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md
  - entries/2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served.md
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:01:22Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 85 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 21. F3 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania: Eurojust says only 'the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting vulnerabilities in the networks'; it names no VPN, remote-access service or internet-facing device. The two route… | applied: Dystopia Detection names only Eurojust's two routes (stolen login credentials, exploited vulnerabilities in the networks); the takeaway's "those two access routes" now matches.
- 22. F11 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania: A damage estimate (losses above EUR 355 million) that changes no defender decision; cut it and keep the attack method and the victim notification route. | applied: Dystopia drops the EUR 355 million losses figure and keeps the 12,000 victims (Eurojust passage re-read).
- 25. F14 2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served: (low confidence) summary restricts the outcome to 'the one reporting site', but the Wordfence page says Blue Fox Marketing 'reported that installed Core files on affected 1.20.5 and 1.21.5 sites matched WordPress.org checksums' (plural sit… | applied: Popup Maker summary and registry incident summary say "on the Core 1.20.5 site Blue Fox Marketing investigated".
- 26. F3 2026-12-15/popup-maker-core-1-17-1-to-1-24-0-notification-feed-served: (low confidence) the Wordfence page lists only 'Persistence: cron event `xjox_hb` and options matching `xjox_[0-9a-f]{6}_cfg`' and does not say the cron event recurs; 'recurring' is the entry's inference. Say 'a scheduled (cron) event'. | applied: Popup Maker Detection says "a scheduled (cron) event".

## Notes from the main agent

- Etherscan status page: the extract carries no date; the raw HTML (`quote-bodies/b04186c9ee0bb64f.html.txt`) prints "Posted Dec 14, 2026" with `data-datetime-unix="1797229072000"` = 2026-12-14 06:17:52 UTC. The NemesIIS sourcing_note and the two "Etherscan, 2026-12-14" cites rest on that.
- AIR page: "385 repositories across about 50 hijacked accounts" in the summary and "By 10 December AI Hulud had reached more than 400 repositories in about 50 accounts" in the body, both AIR; Dark Reading relays the second.
- Microsoft DEUTZ page: "to fully or partially automate the attack", "this incrementing has not been directly confirmed by our own data", and the Startup-folder paragraph are in the cached extract.
- Huntress page: the "Cloudflare WARP and several commercial VPN exits ... thousands of legitimate users" line sits in its blocking-guidance paragraph.
- verify_in_this_iteration: the PAN-OS `mitigation-only` status was dropped because every supported branch lists a fixed build (re-read the advisory's Solution table, and the unsupported-versions row).
- verify_in_this_iteration: the Vite Detection clause and section sentence added from SecurityWeek (Havoc Demon loader continuation).
