# Brief verify.iter4: cold-reader verification, iteration 4, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-21T0355Z-intel
- Iteration: 4, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-21T0355Z-intel/scope.iter4.yaml. Write verification.iter4.claims.yaml, verification.iter4.findings.yaml and verification.iter4.notes.yaml under work/2026-12-21T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-21T0355Z-intel iter4` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md
- Run record: runs/2026-12-21/2026-12-21T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - - Updated: Keycloak CVE-2026-127227 (BleepingComputer's report of suspected exploitation, unconfirmed; CERT-EU does not report it and CISA KEV does not list the flaw; priority and `cves[].status` unchanged). Valais IT-provider attack (the staff federation's own notice, Keystone-SDA statements from…
- Gate result (check_run.py 2026-12-21T0355Z-intel --pre-verify at 2026-12-21T04:48:57Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503), so the verifier checks these by hand
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 17 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 9 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 3 page(s) mark none; 3 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-21T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-21T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-21T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: The blue News/Keystone-SDA text says only 'Bei einem Cyberangriff auf einen IT-Dienstleister' and 'die Gemeinde Liddes, die denselben Dienstleister nutzt'; it never says the provider manages the federation's member database (its only 'Mitg… | applied: confirmed on the cached FMEP notice ("chargé notamment de la gestion de notre base de données des membres"); the Exposure clause now cites it
- 2. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: https://www.lupovis.io/blog/ai-agent-lost-foothold-ransomware-cron says only 'Did the 07:00:57 launch reach the victim? ... The most likely reading is that the connection attempts timed out on the attacker's own server ... We cannot see th… | applied: record summary now bounds the hedge to the 15 December launch, as the section does
- 3. F4 runs/2026-12-21/2026-12-21T0355Z-intel: The note says the Valais entry states a 9 versus 13 December date conflict. entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md carries no 13 December date anywhere (grep for '13 Dec', '2026-12-13', 'conflict', '… | applied: the note's clause on a 9 versus 13 December conflict is deleted: the entry carries no 13 December date
- 4. F11 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: Loose scope: the same note calls the Liddes commune's statement first-hand, and Keystone-SDA (https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037) gives the commune's own count ('Personen… | applied: sourcing_note narrowed to the claimed 20,000-address and 600-police-record counts

## Notes from the main agent

None.
