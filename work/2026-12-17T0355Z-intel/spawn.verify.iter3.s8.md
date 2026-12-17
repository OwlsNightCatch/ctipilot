# Brief verify.iter3.s8: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s8.yaml. Write verification.iter3.s8.claims.yaml, verification.iter3.s8.findings.yaml and verification.iter3.s8.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s8` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter3.s8.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, sources, sourcing_note, summary)
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields body, evidence, sources, sourcing_note)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note, summary)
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

- 21. F14 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: The cited BACS page (https://www.bacs.admin.ch/de/26-ki-agenten-2-de) says only 'In diesen Analysen hat das BACS ebenfalls Hinweise zu über 1’000 Cybervorfällen gefunden, welche von KI-Agenten durchgeführt wurden und bei welchen teilweise… | applied: BACS section: "worldwide" dropped
- 22. F4 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: Read against the 2026-12-17 section (check 10g): the BACS report the new section cites (20261216_Bericht_Cyberbedrohung-KI-DE.pdf, section 6) publishes a list of HTTP User-Agent strings ('Web-Anfragen von unbekannten externen IP-Adressen m… | applied: BACS Detection: indicators shared with operators, and the report lists HTTP User-Agent strings that should raise an alert (strings not copied)
- 23. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: (low confidence) The grammar ties the outbound-blocking advice to the unpatched-system condition. In the report the geoblocking advice follows 'Wenn das Einspielen von sicherheitsrelevanten Patches nicht sofort möglich ist', but the egress… | applied: BACS section: geoblocking tied to the unpatchable case, egress blocking stated as separate advice
- 24. F11 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: (low confidence) 'disagree' is stronger than either page. The report says 'bislang keine Hinweise auf die Motivation oder den Typ der involvierten Bedrohungsakteure' (and assumes 'eine Vielzahl von Bedrohungsakteuren'); the SRF interview a… | applied: BACS record summary: differ
- 29. F3 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The CSA sentence is 'Defused has not published the evidence behind the AI attribution, and no independent party has confirmed it', where 'it' is the AI attribution, which is what the 2026-12-17 section and the evidence quote say. The recor… | applied: NetScaler record summary: the CSA states the KEV point and that no independent party confirmed the AI attribution
- 32. F3 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: (low confidence) Lupovis lists 'Writes to vmwSRPSecret and LDAP Password Modify extended operations from hosts that are not vCenter nodes' as one of its 'New indicators from 16 December', and its hunting section says only 'ordinary clients… | applied: VMware: writes and Password Modify operations are among Lupovis new indicators

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
