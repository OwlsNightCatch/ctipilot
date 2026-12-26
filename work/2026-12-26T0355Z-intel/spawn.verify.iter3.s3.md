# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md
  - entries/2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip.md
  - entries/2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password.md
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md (update, fields actions, body, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:15:36Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 72 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: Untranslated German quote added by this run; it renders in the reader-facing 'Quoted from the reporting' block and has no original field. The status page the entry already cites says it in English: 'Only this version closes the vulnerabili… | applied: evidence quote replaced with the status page English sentence
- 7. F3 2026-12-26/adminer-unauthenticated-remote-code-execution-through: The cited page does not say the driver is enough. It says 'The published attack needs four things to be true: the pdo_pgsql driver is present, the web server can open a connection out ..., the temporary directory allows programs to run, an… | applied: driver can be present on MySQL-only installs; no claim it is sufficient
- 8. F11 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: 'it' reads as the Web Tier, the nearest noun; RSA-2026-21 puts the check on the proxy ('Enforce the structural validation in the WAF or reverse proxy'). Write 'have the WAF or proxy validate requests against the CtkipService WSDL'. | applied: names the WAF or proxy
- 9. F11 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: The body never names CVE-2026-103052, and the sentence before it describes one flaw caused by bundled Axis, so 'this flaw and the Axis flaw' is unreadable as two ids; RSA's 'CVE Identier(s)' line gives 'CVE-2026-103052, CVE-2026-90436'. Wr… | applied: both CVE ids named on the EUVD clause; RSA lists both
- 10. F11 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip: Access logs do not normally hold request bodies, and the condition 'where request bodies are logged' sits after the citation, so it reads as attached to CISA's description. Lead with the runnable sign: 'process starts under the web applica… | applied: process sign first, SOAP fault where a WAF or proxy logs bodies
- 19. F8 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: 7.0.23 is a dead end. The cited release notes say 'This is the final release of Ops Manager 7.0 ... reached end of life (EOL) ... Upgrade to at least Ops Manager 8.0 immediately', and the cited alerts page lists 7.0.23 itself as affected b… | applied: action moves 7.0 installations to 8.0.29 or later; 7.0.23 named a stopgap
- 20. F8 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password: The fix for the earlier 'unexpected' wording narrowed the sign to administrators. The flaw resets any local user (BleepingComputer: 'reset the password of any local user'; its log check says 'unexpected password reset events' without that… | applied: reset sign covers any local account

## Notes from the main agent

None.
