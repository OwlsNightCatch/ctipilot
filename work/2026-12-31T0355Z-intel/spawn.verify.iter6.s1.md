# Brief verify.iter6.s1: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter6.s1.yaml. Write verification.iter6.s1.claims.yaml, verification.iter6.s1.findings.yaml and verification.iter6.s1.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter6.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md
  - entries/2026-12-31/cve-2026-52728-and-cve-2020-15175-glpi-two-flaws-cisa-lists.md
  - entries/2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network.md
  - entries/2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter6.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass.md (update, fields actions, body, sources, sourcing_note, summary)
  - entries/2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader.md (update, fields body, evidence, sources, sourcing_note, techniques, verification)
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md (update, fields body, classification, cves, evidence, sources, sourcing_note, title)
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, body, cves, headline, sources, summary, tags, title)
  - entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md (update, fields actions, body)
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md (update, fields actions, body, classification, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification)
  - entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md (update, fields actions, techniques, body)
  - entries/2026-12-29/cve-2026-149118-apache-activemq-classic-websocket.md (update, fields actions, body, classification, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, verification)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 5, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 5.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:37:35Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 164 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 187 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network: The lower bound is missing, so the line counts 1.1.x and older installs that listened on localhost. Pluto: 'On npm, that means mcp-http-server 1.2.0 through 1.2.4, and the command and filesystem servers from 1.2.0 through 1.2.29' and 'The… | applied: exposure and cves[].affected give the 1.2.0 lower bound (Pluto re-read) | now: "**Exposure:** hosts that started a server on `mcp-http-server` 1.2.0 through 1.2.4 (command and filesystem servers 1.2.0 through 1.2.29) with a port and no host argument on a reachable network ("
- 3. F11 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The summary this fire rewrote names one of the two preconditions. The 2.690 release notes say 'Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled', which the body and cves[]… | applied: summary names both preconditions | now: (no claim row held the quoted text: check the file)
- 4. F11 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: Page advisory: the cited page carries a section headed 'Instructions for AI agents' (guidance on verifying and reporting findings). It was read as data and not followed, and the entry takes nothing from it. No change needed. | declined: no change asked: the page's section addressed to AI agents was read as data
- 7. F8 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset: A branch without a fix is missing. https://access.redhat.com/security/cve/cve-2026-136270, "Package states (unfixed or not affected)": "Red Hat OpenShift Container Platform 4 | openshift/ose-rhel-coreos-8 | Affected", the same for coreos-9… | applied: OpenShift 4 and 5 node images named as affected without a fix, in the text and cves[].fixed (Red Hat page re-read) | now: (no claim row held the quoted text: check the file)

## Notes from the main agent

None.
