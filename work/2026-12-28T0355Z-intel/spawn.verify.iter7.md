# Brief verify.iter7: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-28T0355Z-intel/scope.iter7.yaml. Write verification.iter7.claims.yaml, verification.iter7.findings.yaml and verification.iter7.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house.md
  - entries/2026-12-28/basware-intruders-took-historical-supplier-and-invoice.md
  - entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md
  - entries/2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side.md
  - entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md
  - entries/2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s.md
  - entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-28T0355Z-intel --diff --out work/2026-12-28T0355Z-intel/verify.iter7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce.md (update, fields actions, body, cves, evidence, sourcing_note)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields sources, body)
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 6, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 6.
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T06:13:01Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 12 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-28T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-28T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F8 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s: (low confidence) The Detection bullet's self-hosted clause leans on 'unfamiliar' with no baseline (the word is Hudu's own: 'review them for unfamiliar API activity'). The bullet's first clause, 'password reads through MSPbots API keys', ma… | declined: 'unfamiliar API activity' is Hudu's own wording; the bullet already names password reads through MSPbots API keys, and narrowing the search to one key would say more than Hudu does
- 2. F9 2026-12-28/basware-intruders-took-historical-supplier-and-invoice: Stale and superseded. Ramirent's own notice (https://www.ramirent.com/stories/security-incident-at-our-service-provider-basware/, published 2026-12-22, modified 2026-12-24, read fresh this pass) now opens: 'Basware ... has confirmed that o… | applied: Ramirent's own notice (24 December update) replaces the Yle relay; Yle dropped from sources | now: "Ramirent first listed supplier, invoice and user-account data as possibly affected, but later said Basware confirmed only a very limited amount was, with no indication of misuse ("
- 3. F4 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side: The primary (https://www.rcesecurity.com/advisories/cve-2026-110355/) states 'Date published: 2026-10-20'. 2026-12-25 is the publication date of the corroborating Previdian page and of the CVE record, not the underlying event as the primar… | applied: event_date set to the primary advisory's publication date 2026-10-20 | now: "{"classification": {"credibility": 1, "reliability": "B"}, "event_date": "2026-10-20", "priority": "notable", "techniques": ["T1190"], "verification": "multi-source"}"
- 4. F3 2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side: RCE Security (https://www.rcesecurity.com/advisories/cve-2026-110355/) says the flaw 'can trigger the `PHPExec` converter for command execution when a PHP binary is available'. 'Follows' drops the 'can'. Write 'command execution can follow… | applied: 'can follow' | now: "…endpoint passes request parameters to imperia's template engine, where `TEMPLATE` names a view template; command execution can follow when a PHP binary is available, and a proof of concept is public ("
- 5. F7 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer: (low confidence) The entry states no Swiss or public-sector nexus (sectors: education only), and no clause names the ground that earns an out-of-nexus incident its place; the nearest is 'offline in every region'. One search for Swiss use o… | declined: the entry states the ground: the platform was taken offline in every region, a single-provider outage of global scale, and it carries an action for every institution on it
- 6. F8 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer: (low confidence) https://www.blackboard.com/outage-updates says the independent forensic analysis by an outside firm 'is ongoing'; without it an uncontacted institution reads the no-access statement as final. 'It says ... occurred elsewher… | applied: the no-other-access statement now carries that an outside forensic analysis continues | now: "…says it has contacted every institution it believes directly affected, that no unauthorised data access occurred elsewhere (an outside forensic analysis continues), and that it rotated potentially exposed credentials ("
- 7. F8 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: The hunt misses the second vulnerable endpoint. Halo's status page (10:19 PM UTC, 27 Dec) says "A second endpoint with the same vulnerability has been identified" and its WAF rules add "/api/kbarticle/vote"; Huntress lists "POST /api/kbart… | applied: Detection bullet and actions[1] look for POSTs to /api/kbarticle/vote too, cited to Huntress's reading of Halo's rules | now: "…server, snapshot it and copy the IIS logs before rebooting, patching or cleaning up, then check for unknown API applications, changed administrator passwords and anonymous POSTs to /api/Tickets or /api/kbarticle/vote, a…"
- 8. F11 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: Huntress says "Snapshot the server and copy the IIS logs before you reboot, patch or clean up. The exploit deletes its own files." The action keeps only "patching"; write "before rebooting, patching or cleaning up". | applied: actions[1] says before rebooting, patching or cleaning up | now: "…server, snapshot it and copy the IIS logs before rebooting, patching or cleaning up, then check for unknown API applications, changed administrator passwords and anonymous POSTs to /api/Tickets or /api/kbarticle/vote, a…"
- 9. F11 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: Huntress names "unexpected password resets, payment changes or software installs"; software installs, the riskiest of the three, is dropped. Add "software install" to the takeaway. | applied: takeaway names password resets, payment changes and software installs | now: "…an IT provider runs your tickets on HaloPSA, ask whether it is self-hosted and what it has done, and confirm unexpected password resets, payment changes or software installs arriving through its ticket email by phone ("
- 10. F11 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce: The sentence changes no task (upgrade and keep off the internet) and reads as if Strict mode protects an unpatched unit. Midnight Blue (https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a, read fresh; cited by the referenced 202… | applied: Strict mode sentence cut: it changed no task and could read as protecting an unpatched unit | now: (the sentence no longer stands)
- 11. F11 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce: Third statement of the same advice, after actions[0] and the Defender takeaway. Cut the closing sentence of the section. | applied: closing sentence of the section cut | now: "keep the management interface off the public internet."

## Notes from the main agent

- verify_in_this_iteration: the Basware Ramirent clause now rests on Ramirent's own page (update of 24.12.2026 written that way on the page); read it fresh. Yle was dropped from sources.
- verify_in_this_iteration: the Halo kbarticle/vote bullet and actions[1] against Huntress and Halo's status page.
- verify_in_this_iteration: the Danfoss 2026-12-28 section was cut to its first sentence; the record summary is taken from it.
- verify_in_this_iteration: imperia event_date is now the primary advisory's publication date 2026-10-20.
