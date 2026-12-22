# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-22T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-22T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-22T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-22T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-22T0355Z-intel --diff --out work/2026-12-22T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields sources, body)
- Run record: runs/2026-12-22/2026-12-22T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 1, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - - New: Ivanti cloud ITSM credential-database incident (high: a vendor service suspended and customer Entra ID service-principal secrets abused from 2026-12-19, so any constituency tenant that integrated it holds secrets to rotate; the vendor bulletin and Huntress's post could not be read, so Ivanti…
- Gate result (check_run.py 2026-12-22T0355Z-intel --pre-verify at 2026-12-22T04:48:02Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 24 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 52 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS field-tokens: 4 version(s) or score(s) not on the readable pages of an entry with an unreadable cited page (not machine-checkable; left to the verifier)
  - PASS source-date: 12 source date(s) match the publication date their page marks; 8 page(s) mark none
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-22T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-22T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-22T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: The Hacker News page (https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) states no database access; its only 'database' hit is the list item 'CMDB / Database imports (Database passwords, connection-string crede… | applied: Database-access fact re-cited to Nomios UK and IT-Connect, THN kept for the limited-number and handful statements; sourcing_note names all three
- 2. F3 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: IT-Connect (https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/) says: 'CVE-2026-126124, une vulnérabilité critique (CVSS de 10 sur 10) dévoilée le 8 décembre dans Ivanti ITSM, mais rien ne permet de faire le lien : d'après l… | applied: Reworded to IT-Connect's own wording: critical ITSM flaw disclosed 2026-12-08, cloud version patched since 2026-11-08 per Ivanti
- 4. F8 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: The Detection line drops the telemetry and discriminators the cited Nomios page gives (https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/): 'Using AADServicePrincipalSignInLogs, investigate: Successful au… | applied: Detection carries the log table, discriminators, 30-day baseline and high-permission apps from Nomios; benign-lookalike moved to a Triage line; sign-in geography left out as attacker-range specifics
- 5. F11 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: Advisory: the body names ARTEX as the tooling Ivanti attributes the attack to, but references[] lists only the Ivanti ITSM CVE entry; the store's ARTEX entry (2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse, updated th… | applied: ARTEX entry added to references[]
- 16. F3 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: The cited PDF is two pages and states no version: pdftotext of the fresh download has no 'version' or 'initiale' (it says only 'Le 21/12/2026'). The 'first version' statement is on CERT-FR's report page https://www.cert.cyber.gouv.fr/cti/C… | applied: Dropped the first-version clause, which changes nothing a reader does

## Notes from the main agent

None.
