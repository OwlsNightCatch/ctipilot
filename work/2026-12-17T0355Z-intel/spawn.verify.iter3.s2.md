# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields cves, entities, evidence, sources, body)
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

- 3. F14 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/ lists fixed patch levels only for 7.53, 7.54, 7.77, 7.93, 9.16, 9.18 and 9.20 (plus the HANA XS rows), and says 'Kernel releases… | applied: SAP body: Onapsis fixed levels for kernels 7.53 to 9.20, out-of-maintenance kernels may get no fix and must move to a supported one
- 4. F3 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: On the ICM2SHELL page 'Note that for 7.93 a higher patch level does not always mean a fixed one: PL 419, for example, is still affected. Only the updated PL 401 Stack Kernel, PL 402 (once released) and PL 420 or higher include the fix', so… | applied: SAP actions[1]: a fixed patch level, 7.93 updated PL 401 stack kernel or PL 420 and higher, out-of-maintenance kernels to a supported kernel
- 6. F16 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) Carried over from iteration 1 (declined there on the ground that an ERP application server is not edge, mail, identity or management infrastructure). CVE-2026-120017 is in KEV (added 2026-12-16, per the cisa-kev call), is… | declined: SAP NetWeaver AS ABAP is an ERP application server, outside the v4.95 edge, mail, identity-provider and management class; unsure means high. Priority stays high
- 7. F18 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) watchTowr's own order is 'Preserve audit logs and other system records from affected systems before making changes', then check, then 'Apply SAP Security Note 3849308'. The action leads with 'Apply ... now' and puts the lo… | applied: SAP actions[0] reordered to preserve audit logs, apply the note, then check, as watchTowr orders it
- 8. F11 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) The 2026-12-17 section says what CISA, CCCS and watchTowr state but never mentions an earlier statement that no source reports exploitation, so the record summary states more than its section (check 10d). Cut the clause, o… | applied: SAP record summary cut to what the section states

## Notes from the main agent

- Redis (verify_in_this_iteration, delta 16): the Redis page carries two states, the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line. The keyring path, `rpm --import` and the pin-or-mirror advice are StepSecurity's (TL;DR item 1 and the "no sign the key has been misused" paragraph); the entry does not copy the key fingerprint.
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract.
- F5 (delta 30): the cited ENISA record lists "F5 BIG-IP 16.1.0 <*" and the note that versions past end of technical support are not evaluated; no readable page names 16.1 as past end of technical support, so the entry no longer says it. The 2026-10-21 record's own summary, an earlier fire's append-only text, still says it.
- BACS (delta 22): the report PDF's text is flattened (words split by spaces: "User - Agent s"); read the flattened body for the User-Agent and egress passages.
- Limes changelog and detection pages carry 2026-12-16; SAP stays `high` (finding 6 declined: NetWeaver AS ABAP is outside the v4.95 class); Oracle stays `single-source` (finding 20 declined).
