# Brief verify.iter5: cold-reader verification, iteration 5, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 5, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-15T0355Z-intel/scope.iter5.yaml. Write verification.iter5.claims.yaml, verification.iter5.findings.yaml and verification.iter5.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter5` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential.md
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 4.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T05:24:13Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 88 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-15T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-15T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential: (low confidence) the relative clause 'which also hosts the legitimate update service' attaches to the nearest noun, 'the vendor's official site', and the next paragraph's 'a collector path on that domain' can then be read as the official s… | applied: DEUTZ: "a different domain, which also hosts the legitimate update service, not from the vendor's official site" (antecedent unambiguous).
- 2. F3 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania: LeMagIT's next sentence qualifies the disclosure site: 'Son infrastructure de négociation est en revanche indisponible, de même que celle de divulgation de données volées. Mais cette dernière a commencé à montrer des signes d'instabilité a… | applied: Dystopia adds that LeMagIT says the disclosure infrastructure had shown instability before 9 December.
- 3. F3 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow: (low confidence) the clause rests on the page block headed 'Stand: 14.12.2026' ('Keine Hinweise auf Veröffentlichung von Daten im Darkweb'), but the citation label reads 2026-12-07, the date of the earlier newsletter block. The page states… | applied: PK Softech: the dark-web status clause is labelled "Publica, 2026-12-14" and a matching Stand 14.12.2026 record is added to sources[].
- 4. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: record summary states less than the section: the section's second paragraph also reports that Metnar said the direction (for example China or Russia) cannot yet be confirmed and that Klučka sees indications of a relation to the earlier int… | applied: Czech record summary adds the unconfirmed direction (Metnar) and the indicated link to the earlier intrusion (Klučka).
- 5. F11 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow: record summary states less than the section, which also carries the Migros-Pensionskasse statement, the SEPOS confirmation of protective measures for federal employees with elevated protection need, and Publica's 2026-12-14 status of no da… | applied: PK Softech record summary adds the SEPOS confirmation and Publica's 2026-12-14 status.
- 6. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: SecurityWeek says 'In-the-wild exploitation targeting environment variables, VulnCheck says, started less than 24 hours after the CVE identifier was issued' (CVE identifier published 30 November). The record summary drops 'targeting enviro… | applied: Vite record summary: "exploitation targeting environment variables began less than 24 hours after the CVE identifier was issued", and "much of the activity targets AI and infrastructure credentials".
- 7. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) On the Siemens SSA-774070 page the sentence 'Installing the security update does not invalidate previously compromised credentials or cryptographic keys' sits in the specific mitigations under CVE-2026-145705 (IIS2Bleed),… | applied: NemesIIS section says that for CVE-2026-145705 Siemens cautions the update does not invalidate previously compromised credentials or keys.
- 8. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: A status that can change reads 'as of <date>'. 'no later confirmation appears' carries no as-of date; the bulletin and HashiCorp's status page were both read on 2026-12-15 and show nothing after the 2026-12-14 update, so write 'as of 2026-… | applied: HashiCorp Exposure: "as of 2026-12-15, no later confirmation appears".

## Notes from the main agent

- LeMagIT: the page says the disclosure infrastructure "a commencé à montrer des signes d'instabilité avant la date du 9 décembre"; the entry states that.
- Publica: the page block headed "Stand: 14.12.2026" is now its own sources[] record dated 2026-12-14.
- verify_in_this_iteration: the Vite record summary's SecurityWeek clause keeps "targeting environment variables".
