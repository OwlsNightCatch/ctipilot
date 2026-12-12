# Brief verify.iter6.s4: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter6.s4.yaml. Write verification.iter6.s4.claims.yaml, verification.iter6.s4.findings.yaml and verification.iter6.s4.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter6.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter6.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update, fields summary, immediate_action, actions, body)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:47:50Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 87 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 20 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter5*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 8. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The clause is cited to Novinky, which describes the flaw only as 'Bezpečnostní chyba nazvaná NemesIIS (CVE-2026-142748) se týká technologie Microsoftu, na které běží některé weby a online služby' and never says ASP.NET. No cited page names… | applied: Czech Detection now says "the IIS flaw CVE-2026-142748" (Deník N's wording; no cited page says ASP.NET).
- 9. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: Same gap as the Detection sentence, in the summary: no page the entry cites states in its text that NemesIIS is an ASP.NET flaw (Novinky: 'technologie Microsoftu, na které běží některé weby'; Deník N: 'webového serveru ... IIS'). Align the… | applied: Czech summary now says "the exploited IIS flaw NemesIIS".

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11; `python3 tools/fetch_source.py cisa-kev <CVE…>` prints "not in KEV"). Magnolia's priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- The IIS entry names no Visual Studio fixed build on purpose: the gate refuses the MSRC record API as a citation and the readable MSRC page extract drops the Security Updates table.
- The NemesIIS update section now carries Citrix CTX697427 (read fresh, initial publication 2026-12-10 per its change log) and the canton of Neuchâtel's own 2026-12-11 communique (read fresh, "Publié le 11 décembre 2026").
- Iteration 5 fixes to check first: Apache Exposure/takeaway/summary trigger and interim lists (Striga sections 3 and 9); Magnolia action split; NetScaler KEV citation; Czech "IIS flaw" wording; NemesIIS Citrix and Neuchâtel clauses and record summary; Secret Blizzard sourcing_note.
