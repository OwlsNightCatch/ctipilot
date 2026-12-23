# Brief verify.iter6: cold-reader verification, iteration 6, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 6, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-23T0355Z-intel/scope.iter6.yaml. Write verification.iter6.claims.yaml, verification.iter6.findings.yaml and verification.iter6.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter6` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw.md
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 5.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:22:14Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 8 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 65 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F9 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: (low confidence) The record the 9.3 comes from scores it PR:N and speaks of 'connected VNC clients', while the row says post-auth and also lists LibVNCServer itself. The clause the iteration-3 fix added ('needing no privileges in the libra… | declined: low confidence; the analysis is at its word bound and the row describes the Proxmox vncterm path
- 2. F11 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw: CVE-2026-158251 is in cves[] but no longer named anywhere in the prose, unlike the five console ids, so a reader cannot tie the SDN flaw to its id (the cited EUVD-2026-165072 record is headed with it). Adding '(CVE-2026-158251)' after 'sub… | applied: CVE id restored beside the SDN flaw
- 3. F8 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: Ivanti's own containment instruction of 22 December is missing from the whole entry. The Hacker News (a cited source) quotes it: 'Inbound traffic to your network that appears to be from ITSM, particularly service principal traffic, should… | applied: Ivanti traffic-blocking instruction added, cited to The Hacker News
- 4. F11 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Low severity. XRX26-016 v8 gives release 123.PPP.006.34400 to 'VersaLink C/B415, C/B625, C/B620' only, and lists VersaLink B400, C400, C500, C600, C8000, C9000 and C/B70xx/71xx as not impacted. The section and entry summary name the models… | applied: VersaLink models named in takeaway and record summary
- 5. F11 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms: The label removal left the first half repeating the paragraph's opening sentence, which already says Axpo 'belongs to the north-eastern Swiss cantons and their cantonal utilities' (SRF: 'gehört den Nordostschweizer Kantonen und deren Kanto… | applied: repeated clause cut
- 6. F11 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: After the fix the Exposure line is narrower than the paragraph above it, which reports from Le Matin that former customers and insured persons are affected too (page: 'des clients, d’anciens clients, des assurés et des personnes lésées').… | applied: former customers and insured persons cited to Le Matin in Exposure

## Notes from the main agent

None.
