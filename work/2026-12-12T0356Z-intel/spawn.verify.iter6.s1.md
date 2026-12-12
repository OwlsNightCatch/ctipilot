# Brief verify.iter6.s1: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter6.s1.yaml. Write verification.iter6.s1.claims.yaml, verification.iter6.s1.findings.yaml and verification.iter6.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter6.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter6.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, affected_products, cves, sources, evidence, summary, immediate_action, actions)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

- 3. F8 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) Same gap iteration 4 raised and the main agent declined: cves[].affected and the update section add five Visual Studio versions as affected but no fixed build, while MSRC's affectedProduct data for CVE-2026-105519 (https:/… | declined: MSRC's affectedProduct feed gives the Visual Studio builds, but the gate WARNs on citing the record API (record-api-citation) and refuses fixed values no cited page states; the readable MSRC page extract drops the table. The entry states M…
- 7. F5 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The KEV statement stands alone in its sentence with no citation, and none of the pages the entry cites (CTX697390, CTX697402, NCSC-CH 13354, CERT-FR AVI-1724) carries KEV membership. `fetch_source.py cisa-kev CVE-2026-141110 CVE-2026-14111… | applied: NetScaler KEV sentence cites the CISA KEV feed (release 2026-12-11; fetch_source cisa-kev prints not in KEV for the four); source added to sources[]; summary clause dated "as of its 2026-12-11 release".

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia and NetScaler entries cite the CISA KEV catalogue feed for "not in KEV" (catalogue release 2026-12-11; `python3 tools/fetch_source.py cisa-kev <CVE…>` prints "not in KEV"). Magnolia's priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday. The Czech entry's Detection sentence carries no date for the same reason.
- The IIS entry names no Visual Studio fixed build on purpose: the gate refuses the MSRC record API as a citation and the readable MSRC page extract drops the Security Updates table.
- The NemesIIS update section now carries Citrix CTX697427 (read fresh, initial publication 2026-12-10 per its change log) and the canton of Neuchâtel's own 2026-12-11 communique (read fresh, "Publié le 11 décembre 2026").
- Iteration 5 fixes to check first: Apache Exposure/takeaway/summary trigger and interim lists (Striga sections 3 and 9); Magnolia action split; NetScaler KEV citation; Czech "IIS flaw" wording; NemesIIS Citrix and Neuchâtel clauses and record summary; Secret Blizzard sourcing_note.
