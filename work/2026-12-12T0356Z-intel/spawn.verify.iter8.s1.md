# Brief verify.iter8.s1: cold-reader verification, iteration 8, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 8, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter8.s1.yaml. Write verification.iter8.s1.claims.yaml, verification.iter8.s1.findings.yaml and verification.iter8.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter8.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race.md
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
  - entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T06:05:22Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 20 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter7*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter7.txt (check each fix first).

## Deltas

Iteration 7 findings on this brief's entries, numbered as in remediation.iter7.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 runs/2026-12-12/2026-12-12T0356Z-intel: The 2026-12-11 run record (runs/2026-12-11/2026-12-11T0355Z-intel.md line 2220) states the drop as 'no exploitation or proof of concept stated, the per-CVE table unreadable. Reopen on a proof of concept, a KEV listing or exploitation repor… | applied: Run-record NetScaler note now says the per-CVE table the 2026-12-11 drop found unreadable is readable this fire and that the drop's reopen conditions (proof of concept, KEV listing, exploitation reports) were not met.
- 2. F4 runs/2026-12-12/2026-12-12T0356Z-intel: The run record's parenthesis names four items (Microsoft's ARTEX observation, IIS2Bleed public PoC, Hudson Rock, Huntress count 3,374), but the NemesIIS entry's 2026-12-12T04:32:43Z section and record summary also carry Previdian's honeypo… | applied: Run-record NemesIIS note now lists all six merged findings (ARTEX observation, IIS2Bleed PoC, Hudson Rock, Huntress count, Previdian counts, Citrix CTX697427 and the Neuchâtel shutdown announcement).
- 5. F3 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race: (low confidence) Striga says 'The first two are also valid in `.htaccess`', where the first two ways in are `Require host` and 'the older `Allow from` and `Deny from` with a host name'; HostnameLookups and UseCanonicalName DNS are the thir… | applied: Apache body names the two .htaccess-valid directive groups (Require host; Allow from and Deny from); Apache entities also carry product:apache-mod-h2 (same class as finding 3).
- 6. F3 2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race: (low confidence) Striga ties the 20 of 33 result to a lab setup: 'runs our command in 20 of 33 five-minute rounds, median 72 seconds ... That is with ASLR off' (section 7: `setarch -R` in front of httpd, `Require host localhost`). The entr… | applied: Apache body: "in 20 of 33 five-minute rounds with ASLR switched off" (Striga: "That is with ASLR off", re-read in the cache).

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11). Magnolia's priority stays notable on purpose. The IIS entry names no Visual Studio fixed build on purpose (the gate refuses the MSRC record API as a citation; an earlier pass accepted the decline).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- Iteration 7 fixes to check first: run-record NetScaler reopen note and NemesIIS six-finding count; Magnolia and Apache entities; NetScaler Detection line; Apache .htaccess and ASLR wording; Czech flaw label and DIA clause; NemesIIS record summary (second shutdown announced 2026-12-11).
