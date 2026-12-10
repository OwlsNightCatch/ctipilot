# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md
  - entries/2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet.md
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, techniques, title)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update internal, fields cves)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:25:32Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 144 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 7. F3 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: BleepingComputer says only that the samples 'include both internal Nestlé employee accounts and external guest accounts'. It does not say every guest account is in the samples (a 218.4 KB sample and a 62 MB archive against a claimed 987,40… | applied: Exposure: guest accounts "may be among the records the groups claim".
- 8. F4 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: The cited BleepingComputer page has no mention of Holcim (0 hits in both cached bodies). The Holcim claim (Emperador attacked Holcim in early November, per Inside IT) is on the watson.ch article the run read (https://www.watson.ch/wirtscha… | applied: Registry actor:emperador summary no longer states the Holcim clause (not on the cited BleepingComputer page, and the entry does not cite watson.ch).
- 11. F4 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: (low confidence) T1087.004 is Cloud Account Discovery. BleepingComputer and Dow Jones state no attacker behavior: only that the groups claim Entra ID directory records and that BleepingComputer found matching user records. How the director… | declined: T1087.004 kept: the only described behavior is the claimed Entra ID directory records, which is cloud account data; the entry already says how the data was obtained is unknown. A routine non-constituency incident cannot ship with empty tec…
- 31. F4 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: T1059.006 is Command and Scripting Interpreter: Python, but the only cited page (https://www.dragos.com/blog/turntag-ics-malware-struvite) never mentions Python or any scripting language (zero hits for 'python' on the extract and the raw p… | applied: Dragos: The Hacker News (cached, dated 2026-12-09) added as a corroborating source, cited for the Python-tool statement behind T1059.006; T1565.001 added for the altered values.
- 32. F14 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: No page says Dragos is 'the only holder of the telemetry': the cited post itself says 'Public reporting identified affected systems in at least 12 states, and CISA and the FBI issued alerts' for the first wave. 'Deeper reports to its custo… | applied: Dragos sourcing_note rewritten to what the page supports.
- 33. F3 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: The cited Dragos post says only 'An owner without a known good record of controller values has no easy way to confirm what values have been changed' and 'Start with visibility: know which controllers you have, which are reachable from the… | applied: Dragos takeaway limited to reachability, communicating sources and a known-good record of values.
- 34. F8 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: The run's cached The Hacker News article (https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html, quoting a Dragos report) and the Dragos post carry exposure and detection detail the entry drops: first-wave tooling sto… | applied: Dragos Exposure and Detection add the small or remote cellular sites, the models, CIP Security failure and the changed passwords and IP addresses.
- 39. F8 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: The run cached F5's own CNA text for the CVE (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-151540, 'Assigner: f5'; same in the CVE record JSON https://cveawg.mitre.org/api/cve/CVE-2026-145717) and the entry does not use it. It stat… | partial: F5 CNA record via EUVD added as a source and carried (TMM data-plane impact, EoTS caveat). The iRule mitigation text is on the CVE record API only, a MITRE per-CVE page that cannot be cited, so "F5's mitigation" stays unspecific.
- 40. F4 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: (low confidence) EUVD-2026-151540 (Assigner f5, in the run cache) prints 'Exploited since Dec 9, 2026, 12:00:00 AM', so the absolute 'No source gives a start date' is literally contradicted by a record the run read. The date equals the CIS… | applied: F5 Detection: no cited source gives an observed start date, EUVD flags exploitation since 2026-12-09 (KEV listing day).

## Notes from the main agent

- PAN-OS (CVE-2026-0342): priority moved high to critical under v4.95 (vendor reports exploit attempts, exploit maturity Attacked, unauthenticated, network, firewall and Panorama, no default mitigation on PA-Series, VM-Series or Panorama), with a new immediate_action: check that the action names the fixed hotfixes the advisory lists and nothing the page does not say.
- Linux (CVE-2026-52910): verification is now `single-source-national-cert` (CISA catalogue listing is the exploitation source, EUVD flag probably mirrors it); fixed list now matches the EUVD affected-products line. The EUVD cached body `9a6b12d3a2858ffc.extract.txt` holds the fixed releases and the CVE text.
- F5 APM: the F5 CNA record in EUVD (EUVD-2026-151540) is a new corroborating source; the iRule workaround text is on the CVE record API only and is deliberately not cited.
- Dragos: The Hacker News page (cached, `date_published` 2026-12-09) is a new corroborating source, cited for the Python-tool statement and CIP Security detail.
- TeamViewer: verification is now single-source; fixed list completed from the bulletin's version table.
- NemesIIS: body trimmed in place to the word bound while adding the legacy path handling prerequisite and interim measures; exposure window now "since 2026-12-08" throughout.
- Apereo (2026-09-11 entry): CrowdStrike passages are in the raw cached body `a7f7d3ce218ca63d.html.txt`, the extract is truncated.
- Run record: the notes now state four new entries plus one KEV-tag record for the KEV coverage.
- verify_in_this_iteration: findings 14, 15, 16, 18, 21, 27, 42 to 51 and 53 are the ones with the largest text changes.
