# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, evidence, sources, sourcing_note, body)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, summary)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 1.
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

- 2. F13 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories: (low confidence) Neither source states a disagreement. GitGuardian's sentence is narrow ("We saw no commit with this pattern after 02:25 UTC on Dec. 7, through Dec. 13") and the same post reports two result repositories created on Dec. 13… | applied: AI Hulud body presents GitGuardian's and AIR's activity observations side by side without a "differ" claim; sourcing_note says only GitGuardian cannot say whether the wfx-loot operator is the same.
- 3. F4 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories: (low confidence) AIR says only "Each one reuses the repository's previous commit message and date, so the log shows nothing new. Only GitHub's push time gives them away." No cited page says a legitimate configuration change has a commit da… | applied: AI Hulud Triage drops the legitimate-commit-date clause and keeps the AIR discriminator (message and date copy the previous commit, later GitHub push time).
- 4. F18 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories: (low confidence) One six-step action that restates the body's Detection and Defender takeaway lines nearly word for word (check the machine before revoking, revoke and rotate from a clean device). Its "since 2026-12-03" bound is GitGuardia… | applied: AI Hulud actions[0] trimmed to the bounded account sweep, the keep-out-of-agents step and the wipe-handler check; the since-2026-12-03 bound and the rotation steps are gone.
- 6. F11 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories: Three wording points. (1) "now" is AIR's count as of its 2026-12-10 post and should read "as of 2026-12-10". (2) AIR's own post gives "more than 400 repositories in about 50 accounts" by 10 December beside the 385 that carry the files, so… | applied: AI Hulud: AIR's own 385 and "more than 400 repositories in about 50 accounts by 10 December" both credited to AIR (passage re-read), Dark Reading relays the second figure; sourcing_note "neither" removed.
- 7. F11 2026-12-15/ai-hulud-plants-ai-coding-agent-hook-files-in-repositories: Behaviors the cited pages describe with no id: the token monitor that runs a home-folder wipe when the token stops working (AIR: "installs a token monitor with the handler ... which earlier reports say fires if the token is revoked"; T1485… | applied: T1485 added for the wipe handler (active per attack_data); exfiltration mapping not added.
- 9. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The cited page https://status.etherscan.io/incidents/q6ybsk24b2rw is not undated: its raw HTML prints 'Posted Dec 14, 2026 - 06:17 UTC' (data-datetime-unix 1797229072000 = 2026-12-14 06:17:52 UTC) under the incident update, which the trafi… | applied: NemesIIS sourcing_note says the Etherscan status page was posted 2026-12-14 at 06:17 UTC (raw HTML data-datetime-unix 1797229072 = 06:17:52 UTC, re-read).
- 15. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Both inline citations of the Etherscan page carry no date label, while the page prints 'Posted Dec 14, 2026 - 06:17 UTC'. Once the sourcing_note is corrected, label them 'Etherscan, 2026-12-14' like every other citation. | applied: NemesIIS inline Etherscan cites relabelled "Etherscan, 2026-12-14".
- 16. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The 2026-12-15 update re-read FG-IR-26-280 (raw sidebar: Updated Date Dec 14, 2026; Known Exploited: No), yet the summary and body keep the 2026-12-11 as-of date on a status that was re-confirmed; advance it to the re-read day or leave as… | declined: The 2026-12-11 as-of date is still true; the 2026-12-15 update changed the CVE list and revision note, not the exploitation status.

## Notes from the main agent

- Etherscan status page: the extract carries no date; the raw HTML (`quote-bodies/b04186c9ee0bb64f.html.txt`) prints "Posted Dec 14, 2026" with `data-datetime-unix="1797229072000"` = 2026-12-14 06:17:52 UTC. The NemesIIS sourcing_note and the two "Etherscan, 2026-12-14" cites rest on that.
- AIR page: "385 repositories across about 50 hijacked accounts" in the summary and "By 10 December AI Hulud had reached more than 400 repositories in about 50 accounts" in the body, both AIR; Dark Reading relays the second.
- Microsoft DEUTZ page: "to fully or partially automate the attack", "this incrementing has not been directly confirmed by our own data", and the Startup-folder paragraph are in the cached extract.
- Huntress page: the "Cloudflare WARP and several commercial VPN exits ... thousands of legitimate users" line sits in its blocking-guidance paragraph.
- verify_in_this_iteration: the PAN-OS `mitigation-only` status was dropped because every supported branch lists a fixed build (re-read the advisory's Solution table, and the unsupported-versions row).
- verify_in_this_iteration: the Vite Detection clause and section sentence added from SecurityWeek (Havoc Demon loader continuation).
