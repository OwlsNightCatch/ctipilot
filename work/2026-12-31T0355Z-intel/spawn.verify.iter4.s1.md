# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be.md
  - entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md
  - entries/2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution.md
  - entries/2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network.md
  - entries/2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass.md (update, fields actions, body, sources, sourcing_note, summary)
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields actions, cves, evidence, headline, immediate_action, rule_admission, sources, summary, body)
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md (update, fields actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:16:47Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 161 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F5 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution: The sentence stands after the paragraph's last citation, which is the project issue (UPC Ravada, 2026-11-24), so no link covers it. The fact is right: the Orange Cyberdefense advisory record reads "is_exploited_in_the_wild": false. Fix: mo… | applied: repeated the Orange Cyberdefense citation on the no-exploitation sentence | now: "Orange Cyberdefense reports no exploitation in the wild as of 30 December ("
- 5. F3 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The line is wider than its section (check 10i). The 2026-12-31T04:44:48Z section never says to search web logs or names a backslash request in them, and its compromise check opens with 'After a status 200 hit' with no antecedent, so a read… | applied: section now says which log requests to search and what a status 200 means (advisory re-read) | now: "Standalone SOGo now has a fix: update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests." | CHECK: this claim is unchanged since the finding
- 6. F3 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: Introduced by the iter2 fix (#20). The section and the advisory bound the change: 'Change every password and secret in `sogo.conf` (database, LDAP, OpenID...) and any mail server master password SOGo can read.' Unbounded 'every password an… | applied: secrets bounded to sogo.conf and the mail master password | now: "…the file read, now CVE-2026-160795, for standalone installations too; update SOGo and SOPE, restart, and after a successful exploit request change every password and secret in sogo.conf and the mail master password."
- 7. F18 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The only compromise check for mailcow sits inside an action labelled 'Standalone SOGo'; a mailcow team works actions[0] and [1] and skips this one, so the check for the exploited flaw is lost to them (before this fire actions[2] was addres… | applied: compromise check addressed to every exposed server, mailcow included | now: "…update SOGo and SOPE to 5.12.15 and restart. On every exposed server, mailcow included, check web logs for the forms the nginx rules block, Dovecot logs (mailcow) for master-user logins not from SOGo or localhost, and d…"
- 8. F8 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: A condition that decides who is exposed is missing. The cited Alinto advisory says 'Apache with the `nocanon` option, which our default configuration uses', so a standalone Apache install on SOGo's shipped configuration is exposed by defau… | applied: added that SOGo's default Apache configuration uses nocanon (advisory re-read) | now: (no claim row held the quoted text: check the file)
- 26. F11 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset: The fix for the Debian 11 gap reached the body ("no fix is listed for Debian 11") but not cves[].fixed, whose "none listed for" list still names only Ubuntu and RHEL. The cited Debian tracker has rows for bookworm, trixie, forky and sid on… | applied: Debian 11 added to cves[].fixed | now: "…2.2 to 2.44", "fixed": "RHEL 8, 9 and 10, Ubuntu 22.04 and later, Debian bookworm and trixie packages; none listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older", "auth": "post-auth", "vector": "local"}"
- 33. F11 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers: An 11 December forward-looking statement stands where the primary of 30 December gives the current state: 'Der Zugang zu den digitalen Kundendiensten bleibt aus Sicherheitsgründen weiterhin eingeschränkt' (https://www.cash.ch/news/top-news… | applied: replaced the 11 December forward statement with the current state from cash.ch | now: "Its digital customer services remain restricted (" | CHECK: the log names 11 December, no sentence of the entry does

## Notes from the main agent

None.
