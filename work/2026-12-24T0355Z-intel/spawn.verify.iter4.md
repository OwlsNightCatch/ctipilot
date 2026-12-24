# Brief verify.iter4: cold-reader verification, iteration 4, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 4, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-24T0355Z-intel/scope.iter4.yaml. Write verification.iter4.claims.yaml, verification.iter4.findings.yaml and verification.iter4.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter4` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md
  - entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
  - entries/2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited.md
  - entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T05:29:21Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 95 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 128 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 32 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-24T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-24T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: (low confidence) This fire's rewrite to 'such attacks' can read as 29 attacks on Swiss companies and critical-infrastructure operators. The Keystone-SDA page says only 'in der Schweiz 29 bestaetigte Cyberangriffe mit sogenannten KI-Agenten… | applied: summary now says 29 confirmed AI-agent attacks in Switzerland
- 2. F11 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: Residual of iteration-2 finding 11: the entry covers two CVE records, and this Exposure clause still says 'the CVE record' without naming which. Both records say 'Quantum CatDV <10.8.1', so write 'the CVE-2026-156441 record states no lower… | applied: neither CVE record states a lower bound, both cited
- 3. F11 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure: 'also fixes' follows a clause that states no fix, so the headline never says the anonymous leak is patched and the verb has no clear subject. Suggest 'Samba fixes anonymous SMB hash leak (PoC reported) and pre-auth AD DC LDAP overflow'. | applied: headline says Samba fixes both flaws
- 4. F11 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command: The same entry's first action upgrades every host, and the flaw was attacked before the 2026-12-01 fix, so a reader running this log search afterwards finds no "unpatched host", while the request that matters is one made while the host was… | applied: request made while the host was unpatched
- 5. F8 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do: The vendor's required measures include a step the entry never names: STARFACE release notes (https://www.starface.de/support/de/versionhistory.php, all three hotfix records) say 'Bei Nutzung von STARFACE Connect zusätzlich einen Hardware-I… | applied: STARFACE Connect hardware-ID change added to takeaway and action
- 6. F2 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline: The vendor claims, including this fire's new Exposure, Defender takeaway and update-section citations, rest on the status page root, a slug-less dashboard (component list such as "US Data Center ... Major Outage" plus rolling incident post… | applied: every status page citation re-pointed to the incident page, which carries the same posts

## Notes from the main agent

- IBM's bulletin node/7301977 writes the CVE-2026-16995 base score as "9"; the entry's 9.0 is the same value, not a defect.
- The GitLab issue page for CVE-2026-137688 marks no publication date; finding 32 was declined for that reason.
- YOOtheme (CVE-2026-154967) stays priority notable: no source shows YOOtheme Pro use in the constituency and no exploitation is reported. Its action keeps the web-root check because mySites.guru advises it. Both were decided in iteration 2; report them again only with a new source fact.
- The Quantum CatDV bulletin page prints no publication day, so it is cited as read on 2026-12-24.
