# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-28T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/basware-intruders-took-historical-supplier-and-invoice.md
  - entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md
  - entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md
  - entries/2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-28T0355Z-intel --diff --out work/2026-12-28T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce.md (update, fields actions, body, cves, evidence, sourcing_note)
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T05:28:17Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 13 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-28T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-28T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 2. F5 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s: The Detection line cites only SMTPedia, which asks to preserve Entra sign-in and audit logs and names none of these signs. They come from Guardz ("Sweep for new app credentials, consent grants, role assignments, inbox rules and transport r… | applied: Entra bullet cites Guardz | now: "Entra ID: new app credentials, consent grants or role assignments, and non-interactive or service-principal sign-ins by the MSPbots application ID doing anything new ("
- 3. F8 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s: A Hudu customer whose MSPbots key had no password access would rotate nothing. The cited Hudu post says: "Rotate any credentials written directly in articles or company notes. An API key may be able to read these even without password acce… | applied: MSPbots action adds credentials typed into Hudu articles or notes | now: "…until MSPbots says reconnecting is safe, and rotate the secrets it used, the IT Glue or Hudu passwords those keys could read and any credentials typed into Hudu articles or company notes, former integrations included."
- 4. F8 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s: The action says search but not keep, so logs can age out before or during the review. The cited SMTPedia says "Preserve audit logs, including Entra sign-in and audit logs, from 23 December onward before anything rotates them out", and Hudu… | applied: log action now exports and keeps before searching | now: "Export and keep, then search, Entra ID, Exchange and documentation-tool audit logs from 23 December for MSPbots application sign-ins, new app credentials or consent grants, new inbox or transport rules and bulk password…"
- 5. F9 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce: This fire added CVE-2026-129713 to cves[] as a fourth row: a 2026 identifier, from Danfoss's 2026-11-20 advisory, rated "vector: zero-click" (the CNA record's vector has UI:N). The note, written for the three 2025 flaws, now contradicts th… | applied: Danfoss sourcing note scoped to the three Claroty flaws, field added to the record | now: (no claim row held the quoted text: check the file)
- 6. F3 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s: (low confidence) SMTPedia dates the confirmation: "On 25 December Huntress confirmed malicious use of MSPbots Entra applications in other partner environments". The entry's word order reads as if the use itself took place on 25 December. F… | applied: the 25 December date now sits on Huntress's confirmation | now: "On 25 December it confirmed malicious use of MSPbots Entra applications in other environments, and more than 450 IT Glue passwords were read at a second MSP in about 12 minutes ("
- 11. F3 2026-12-28/basware-intruders-took-historical-supplier-and-invoice: The summary has customers, in the plural, reporting that records were taken. Only Islington says taken, and only of information "relating to Islington Council". https://www.equans.be/en/basware-security-incident says "This may have exposed… | applied: Basware summary, title and headline separate taken from exposed | now: "Invoice-processing provider Basware told customers that an unauthorised party accessed its systems between 15 and 21 December 2026. Islington Council says its supplier and invoice records, possibly with bank details, we…"
- 12. F3 2026-12-28/basware-intruders-took-historical-supplier-and-invoice: The bound is dropped, so Basware's confirmation reads as covering all customers' records. The Islington page says Basware "took information relating to Islington Council, including historical supplier and invoice records" (the subject ther… | applied: Islington clause bounded to records relating to the council | now: "), and Islington Council says Basware confirmed that historical supplier and invoice records relating to the council, which may include names, contact details and bank account information, were taken ("

## Notes from the main agent

- Halo status page, Pexip pages, Basware case study: no publication date in metadata (see the entries' source dates).
- verify_in_this_iteration: Basware title, headline and summary against Equans and Islington (taken is Islington's, exposed is Equans's).
- verify_in_this_iteration: Pexip headline, title and opening sentence against the bulletin rows.
