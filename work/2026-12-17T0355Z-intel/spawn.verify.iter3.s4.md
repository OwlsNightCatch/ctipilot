# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement, fields evidence, sources, sourcing_note, body)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:32:23Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 96 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 10. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: the page's words are 'If the patch has not been automatically applied, customers should manually apply it as soon as possible.' The entry attributes a flat 'must' to Barracuda for the manual application (the page uses 'must' only for the 9… | applied: Barracuda body: should be applied manually as soon as possible
- 11. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) the page says 'If customers have turned off automatic patching, Barracuda recommends setting appliances to automatically receive patches' and, for every customer, 'confirm that patch BNSF-40690 has been applied'; it never… | applied: Barracuda Exposure: Barracuda recommends automatic patching and asks every customer to confirm BNSF-40690
- 12. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: the cited Mandiant page says 'crafted mail metadata to be accepted and recorded in a mail log handled by this endpoint' and 'a mail log-related web endpoint'; the word 'inbound' appears nowhere on the page (grep of both the cached body and… | applied: Barracuda Detection: mail log records
- 13. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) the vendor's own Affected Products table (in the raw copy eef4f661f0664475.html.txt, dropped from the extract) lists 9.4.x, 9.3.x, 9.2.x and 9.1.x and earlier as affected, patch BNSF-40690 for 9.4.x, 9.3.x and 9.2.x, and '… | applied: Barracuda cves[]: affected per Barracuda table 9.4.x, 9.3.x, 9.2.x, 9.1.x and earlier; fixed per branch
- 14. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) the page says 'it does not remove files or configuration changes an attacker may already have made on an appliance'; the 'may' is dropped, so the clause asserts such changes exist. Same shape in the summary, immediate_acti… | applied: Barracuda: "may already have left/made" on summary, immediate_action, actions[1], Detection and takeaway
- 18. F3 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania: (low confidence) The DOJ release states the 1,830 count as its own ('The Akira ransomware group is believed to be responsible for at least 1,830 confirmed attacks in the United States'); only the USD 400 million is the FBI's ('As of Decemb… | applied: Dystopia record summary: DOJ count and FBI estimate attributed separately
- 19. F4 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania: (low confidence) sourcing_note, changed this fire from 'could not be read' to 'is not available'. The release exists: the cited DOJ page links it (https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-g… | applied: Dystopia sourcing_note: Europol release could not be read
- 33. F3 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) NCSC-NL's NCSC-2026-0276 prints its own '## Kans medium ## Schade high' rating and an '## Interpretaties' paragraph, and CERT-FR prints a '## Risques' list, so 'neither with independent assessment' overstates. Drop the cla… | applied: Veeam sourcing_note: independent-assessment clause dropped
- 34. F11 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: Record summary states more than its section: the 2026-12-17 section carries only the CISA KEV addition and the CCCS context, and 'upgrading the console is now the first task' is stated only in the body's Defender takeaway and actions. End… | applied: Veeam record summary ends at the CCCS report

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
