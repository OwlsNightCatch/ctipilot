# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-02T2049Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-02T2049Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.md, verification.iter3.s2.findings.yaml and verification.iter3.s2.claims.yaml under work/2026-12-02T2049Z-intel/.
- Updated entries (read each whole, check this fire's section and every field its record names, and that the record summary states what the section states; `python3 tools/entry_record.py review <id> --run-id 2026-12-02T2049Z-intel` shows the changes):
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, entities, sources, summary)
  - entries/2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds.md (update, fields body, entities, evidence, sources, sourcing_note, techniques, verification)
- Run record: runs/2026-12-02/2026-12-02T2049Z-intel.md
- Gate result (check_run.py 2026-12-02T2049Z-intel --pre-verify at 2026-12-02T21:36:08Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 25 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 31 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 4 source date(s) match the publication date their page marks
  - summary: 63 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T2049Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-02T2049Z-intel/verification.iter2*.findings.yaml and work/2026-12-02T2049Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 9. F11 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: (low confidence) The newest section's Arista paragraph carries a doubled full stop after the third citation. 'Arista knows of no malicious exploitation' also drops the page's 'not currently aware' and carries no 'as of 2026-12-02' although… | applied: doubled full stop fixed, the Arista statement now reads 'As of 2026-12-02 Arista says it is not aware of any malicious exploitation'
- 10. F11 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: (low confidence) The section's main Arista point is that no fixed release exists as of 2026-12-02 and the script is a mitigation (page Resolution: 'This section will be updated once fixed releases are available'). The record summary omits… | applied: record summary of the Java4Shell entry now says no fixed release yet and the script is a mitigation
- 11. F3 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds: (low confidence) Arctic Wolf's page says 'Arctic Wolf detections surfaced underlying malicious behaviors, including web shells, malicious web-server commands, and malicious outbound communications. These behaviors were surfaced in an LLM-a… | applied: 'regardless of the model behind them'
- 12. F11 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds: (low confidence) Arctic Wolf's page names ARTEX, PentAGI, CyberStrikeAI, CAIRN and Redamon as frameworks it observed, so the keys are supportable, but neither the main analysis nor the new section names PentAGI or CAIRN (a grep of the entr… | applied: the section names ARTEX, PentAGI, CyberStrikeAI, CAIRN and Redamon as the frameworks Arctic Wolf observed
- 13. F9 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds: (low confidence) Unit 42's 1.4 s median is the entry's hunting hook (headline, title, Triage line 'the command cadence'), while Arctic Wolf's own telemetry gives a 27 s median in one intrusion and says intervals were 'frequently measured i… | applied: one sentence added: Arctic Wolf's intervals are frequently measured in seconds and its 27-second median is far slower than Unit 42's 1.4 seconds, so cadence is a lead rather than a fixed threshold

## Notes from the main agent

- Veeam entry: iteration 2 asked for Exposure and Detection lines, so the Veeam entry now carries both, taken from Bishop Fox (ports and preconditions, the log sequence on an unpatched console, the 9.3.0 write guards, certificate persistence), and its update section keeps only the delta (the CCCS statement, the chain and no-backport finding, the eleventh Veeam ONE CVE). The main analysis was trimmed to stay under 550 words. The takeaway no longer says only two flaws need no credentials. The two exploited-per-CCCS CVE records keep status patch-available deliberately and the sourcing_note says so.
- Bishop Fox's TCP/9999 and TCP/6180 exposure, the three preconditions (a TCP path, a logged-in agent, a known agent GUID), the unpatched-build log sequence and the 9.3.0 write-guard lines are on the page under Preconditions, Detecting It Safely and The File Write on Patched Servers.
- Date labels as in iteration 2 (Cisco 2026-11-18 First Published with the 1.6 revision in prose, Arista 2026-11-19, CCCS 2026-08-04, Bishop Fox 2026-08-26). The Veeam KB4892 raw page with the fixed-build lists is at work/2026-12-02T2049Z-intel/quote-bodies/49416437e68daa38.html.txt.
- Arctic Wolf: the update section now names the five frameworks Arctic Wolf observed and states that intervals were frequently measured in seconds against a 27-second median in one intrusion.
