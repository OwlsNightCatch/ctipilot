# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-15T0355Z-intel/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter2.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, headline, sources, sourcing_note, summary)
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

- 28. F4 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The sentence is false against the entry's own cited sources and its own next sentence. BleepingComputer (cited in the first body paragraph) says 'the incident involved an unusually high volume of operations' (the body repeats it); forum24/… | applied: Czech Detection now says the sources give no technical account of attacker tooling or on-host behaviour.
- 29. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: Record summary attributes the destruction to the minister. Deník.cz (ČTK) narrates it in its own voice: 'Kyberútok ochromil o víkendu například Portál občana a zlikvidoval vnitřní síť resortu'; only the weeks-long rebuild is the minister's… | applied: Czech record summary: ČTK reported the internal network destroyed, the minister said rebuilding may take weeks.
- 30. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: Deník.cz says 'nelze zatím potvrdit, zda útok přišel ze směru například Číny či Ruska' (for example China or Russia). The entry drops 'for example' and so presents China and Russia as the two candidate directions. Add 'for example' (or 'su… | applied: Czech body says "for example, China or Russia".
- 31. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) forum24/ČTK says 'Adresa účtu, ze kterého byl útok aktivován, pochází z roku 2014 a naposled byla aktivní v srpnu 2025'; the feminine 'byla' agrees with 'adresa', so it is the address of the account that was last active, a… | applied: Czech Detection and takeaway say the address of the account, last active in August 2025.
- 32. F3 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign: (low confidence) The cited Huntress page states no baseline for benign enrolments; it gives the signal as 'a new authenticator ... registered within a minute or two of a My Sign-Ins sign-in from a datacenter address'. The first clause is t… | applied: Hostile Harbor Triage drops the unsourced benign-baseline clause and names shared VPN exits (Cloudflare WARP, commercial VPNs, "thousands of legitimate users", passage re-read) as the lookalike.
- 33. F14 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign: (low confidence) Huntress says 'the best defenses are phishing-resistant authentication and detections built on behavior, not IP reputation', and its Harden list also names restricting OAuth app consent and requiring compliant devices; the… | applied: Hostile Harbor says "Huntress also lists" the controls.
- 34. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) The new section says 'The sources do not say whether the application was exploited through a flaw or reached with valid credentials'; T1190 now rests only on Deník N's unconfirmed single-source flaw claim, which the sourci… | declined: A non-empty mapping is required, an internet-facing application is the reported route and the body states that the flaw-or-credential question is open.

## Notes from the main agent

- Etherscan status page: the extract carries no date; the raw HTML (`quote-bodies/b04186c9ee0bb64f.html.txt`) prints "Posted Dec 14, 2026" with `data-datetime-unix="1797229072000"` = 2026-12-14 06:17:52 UTC. The NemesIIS sourcing_note and the two "Etherscan, 2026-12-14" cites rest on that.
- AIR page: "385 repositories across about 50 hijacked accounts" in the summary and "By 10 December AI Hulud had reached more than 400 repositories in about 50 accounts" in the body, both AIR; Dark Reading relays the second.
- Microsoft DEUTZ page: "to fully or partially automate the attack", "this incrementing has not been directly confirmed by our own data", and the Startup-folder paragraph are in the cached extract.
- Huntress page: the "Cloudflare WARP and several commercial VPN exits ... thousands of legitimate users" line sits in its blocking-guidance paragraph.
- verify_in_this_iteration: the PAN-OS `mitigation-only` status was dropped because every supported branch lists a fixed build (re-read the advisory's Solution table, and the unsupported-versions row).
- verify_in_this_iteration: the Vite Detection clause and section sentence added from SecurityWeek (Havoc Demon loader continuation).
