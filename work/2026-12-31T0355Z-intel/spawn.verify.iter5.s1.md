# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees.md
  - entries/2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os.md
  - entries/2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network.md
  - entries/2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account.md
  - entries/2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers.md
  - entries/2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader.md (update, fields body, evidence, sources, sourcing_note, techniques, verification)
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields sources, techniques, body)
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md (update, fields actions, body, cves, sources)
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, body, cves, headline, sources, summary, tags, title)
  - entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md (update, fields body, classification, cves, evidence, headline, sources, sourcing_note, summary, tags, verification)
  - entries/2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module.md (update, fields body, classification, headline, sources, sourcing_note, summary, title, verification)
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md (update, fields actions, body, cves, headline, immediate_action, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 4, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 4.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T06:27:58Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 163 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-31/cve-2026-81735-ui-tars-mcp-servers-open-to-the-network: The version bound is missing, so the line also counts fixed 1.2.30 installs as reachable from the network. Pluto bounds this exposure to copies with the '::' default: 'On npm, that means mcp-http-server 1.2.0 through 1.2.4, and the command… | applied: exposure bounded to the affected package versions (Pluto re-read) | now: (no claim row held the quoted text: check the file)
- 2. F11 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported: The record summary keeps only one of the two triggers its section gives ('Then, or if an exposed server's logs fall short, change every password and secret'). Alinto (GHSA-q32f-prv7-wr9v): 'If you do not have enough logs and your server wa… | applied: record summary adds the trigger where logs fall short | now: "…for standalone installations too; update SOGo and SOPE, restart, and after a successful exploit request, or where logs fall short, change every password and secret in sogo.conf and the mail master password."
- 4. F11 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers: The summary reads as the complete list of what could be viewed and leaves out the most sensitive part. cash.ch says 'in einigen Fällen auch Vertrags- und Schadensdokumente', and the body and the takeaway use it. Fix: 'Names, customer numbe… | applied: summary names contract and claims documents | now: "…Mobiliar now puts the customers whose data attackers could view at nearly 700,000, up from more than 10,000. Names, customer numbers and e-mail addresses were exposed, in some cases also contract and claims documents."
- 6. F3 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: (low confidence) The clause reports a state the page can only have carried after the 26 December 2.690 release, but it is labelled 16 November and names no read date. The page's metadata still prints 2026-11-16 as published and modified. F… | applied: sentence dated as of 31 December | now: (no claim row held the quoted text: check the file)
- 7. F3 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: The one citation ending this sentence is BSI, whose page never mentions DSA, IKE, Diffie-Hellman groups or Ed25519 (no hit in the extract or raw page) and orders nothing 'immediately'; it carries only the Google Trust Services revocation a… | applied: first clause cited to NSA with mitigate and pairing-based cryptography; Google sentence cited to BSI (NSA page re-read) | now: "**Defender takeaway:** mitigate DSA, IKE groups 22 to 24 and pairing-based cryptography immediately and start moving off P-256 and Ed25519 now ("
- 8. F11 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first: The private-PKI limit comes from the post's later revision, not the 3 December text the label dates: 'Update (12/11/2026): This post has been updated to clarify ... Chrome will not block P-256 root or intermediate CAs in locally trusted pr… | applied: names the later update of the Chrome post, undated because the page prints a US-format date | now: (no claim row held the quoted text: check the file)
- 11. F8 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits: The hunt's limit is dropped, so a team with no hit would clear its phones. The same page, under its hunting step: 'No match does not clear a phone. Two other stealers that use the same buckets send their lookups straight to public DNS reso… | applied: adds that no match does not clear a phone (iVerify re-read) | now: "…recommends iOS 27.3.1, 18.7.13 where iOS 27 cannot run, or 16.7.16 or 15.8.8 on older iPhones, and searching DNS and proxy logs from 19 June 2026 for the bucket hostnames it lists; no match does not clear a phone ("

## Notes from the main agent

None.
