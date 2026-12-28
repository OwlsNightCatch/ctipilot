# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-28T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house.md
  - entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - late coverage: Pexip Infinity — the CERT-Bund advisory of 2026-12-22 reached the 2026-12-24 fire, which read the vendor bulletin and still counted Pexip as patch cycle; the CVE stream's November lead surfaced it today.
  - - Single-source: Pexip rests on the vendor's bulletins, adesso and Blackboard on their own notices, Basware on customers' accounts of its notice, and the MSPbots attack detail on Huntress as relayed, each stated in its sourcing note.
  - - Backlog: the Danfoss row is published as an update on `2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce` and moved to Struck; one row added for the Ville de Lausanne claim.
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T05:21:27Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 13 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-28T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-28T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 2. F4 runs/2026-12-28/2026-12-28T0355Z-intel.md: The committed ledger work/2026-12-24T0355Z-intel/bodies.tsv shows that the 12-24 fire did open the bulletin: https://docs.pexip.com/admin/security_bulletins.htm, extract, 104814 chars, fetched 2026-12-24T04:06:25Z (WID-SEC-2026-5503 at 04:… | applied: run note now says the 12-24 fire read the bulletin and still counted Pexip as patch cycle | now: (no claim row of this entry)
- 3. F8 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: The entry nowhere says to isolate or rebuild a server that shows the signs, although the chain ends in SYSTEM code execution and the WAF alternative in actions[0] leaves the server running. Huntress: "If you find any of these signs, isolat… | applied: Halo action 2 adds isolate the server and rebuild on confirmed code execution | now: "…passwords and anonymous POSTs to /api/Tickets; on any sign, isolate the server, rebuild it where code execution is confirmed, and rotate every password, API key and secret stored in HaloPSA from a clean machine."
- 6. F11 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: Huntress says "endpoint telemetry can't rule them out" and "Don't treat a clean check as proof"; "proves nothing" is stronger. Fix: "so a clean endpoint check does not rule them out". | applied: "proves nothing" now "does not rule them out" | now: "The database, API-key and password-reset stages start no process, so a clean endpoint check does not rule them out."
- 7. F11 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: Huntress describes a behaviour with no id: "**Cleanup.** The exploit deletes its own staged files." (indicator removal, file deletion, T1070.004). It is also the reason actions[1] says to snapshot first. Add T1070.004. | applied: added T1070.004 | now: "{"classification": {"credibility": 1, "reliability": "A"}, "event_date": "2026-12-27", "priority": "high", "techniques": ["T1190", "T1098", "T1059.001", "T1134.001", "T1070.004"], "verification": "multi-source"}"
- 29. F16 2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house: The statement names no access vector and no actor (the body says so) and gives no behaviour beyond the impact (data 'abgerufen und abgeflossen', scope under review), which by the incident bar is routine: at most two sentences plus the SECO… | applied: adesso set to routine and compressed | now: "{"classification": {"credibility": 2, "reliability": "B"}, "event_date": "2026-12-21", "priority": "routine", "techniques": ["T1213"], "verification": "single-source-victim"}"

## Notes from the main agent

- Halo status page, Pexip pages, Basware case study: no publication date in metadata (see the entries' source dates).
- The Danfoss changelog record was redone this iteration as type update (same facts as before).
- verify_in_this_iteration: Basware was rewritten short (routine); check each sentence against Equans, Islington and Yle (Finnish).
- verify_in_this_iteration: MSPbots actions and detection bullets now carry steps from Guardz, Hudu and SMTPedia.
- verify_in_this_iteration: Pexip Exposure (Proxying Edge Nodes) against the network deployments page and the KEV statement against the catalogue feed.
- verify_in_this_iteration: imperia look-back date (20 October, RCE Security public disclosure) and the two CVSS scores.
