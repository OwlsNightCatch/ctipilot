# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, affected_products, cves, sources, evidence, summary, immediate_action, actions)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:02:08Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 78 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 60 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 14 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The KEV clause shares one citation with the fixed-build list, and the Citrix bulletin says nothing about CISA or KEV (grep of the page for KEV, exploit, proof, workaround finds nothing). The fact itself checks out (fetch_source.py cisa-kev… | applied: KEV clause split into its own uncited sentence dated to the read, the Citrix cite stays on the fixed-build list.
- 2. F3 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The CERT-FR advisory lists risks ('Exécution de code arbitraire à distance') and affected versions but nowhere mentions the SVM management IP precondition; that sits only in the Citrix bulletin ('Access to Citrix NetScaler SVM Management I… | applied: SVM management-IP precondition cited to the Citrix bulletin, CERT-FR cited only for the risk list.
- 5. F4 runs/2026-12-12/2026-12-12T0356Z-intel: The Bedag entry's sources are Inside IT, watson.ch and blue News; Polizei.news is not cited, and the entry body carries no tax-administration detail at all (grep for tax/Steuer finds nothing), so both notes (fetch_failures mitigation text… | applied: run record: Bedag sources corrected to Inside IT, watson.ch and blue News, the tax-administration sentence dropped (the entry never held it).
- 9. F12 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: NCSC-CH and CERT-FR both restate the Citrix bulletin (CERT-FR's Documentation lists CTX697390; NCSC-CH's 'Source Advisory' is CTX697390), so one origin looked: restatements count once. The same fire records the FortiManager entry (vendor P… | applied: verification set to single-source (CERT pages restate the vendor bulletin), run record notes say so.
- 10. F16 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The entry's own words call it an urgent patch on an edge class the constituency runs, which is the high bar (plausible exposure plus a decision within 7 days beyond the regular cycle). The bulletin is rated Critical with four pre-auth netw… | applied: priority raised to high: four pre-authentication network-reachable 9.3 to 9.4 flaws on default-exposed edge appliances and NCSC-CH's "upgrade immediately".
- 11. F8 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: The bulletin states 'Secure Private Access Hybrid deployments using NetScaler instances are also affected by the vulnerabilities. Customers need to upgrade these NetScaler instances to the recommended NetScaler builds', which the Exposure… | applied: Secure Private Access Hybrid added to Exposure with the bulletin cite.
- 14. F10 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: Citrix bulletin CTX697402 (https://support.citrix.com/external/article/CTX697402, Critical, initial publication 2026-12-10) lists CVE-2026-141122 (9.4, adjacent, memory overflow with potential RCE) and CVE-2026-141123 (9.4, low-privileged… | applied: CTX697402 read (Critical, CVE-2026-141122 and CVE-2026-141123, fixed in Console 14.1-74.36): added to cves[], sources, summary, body, action, product list and cves_seen.
- 22. F3 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: (low confidence) The page's visible dateline reads 'Delivered on October 13, 2026 • Page updated on October 29, 2026'; 2026-12-02 is only the JSON-LD dateModified. The label differs from the printed publication date by about seven weeks. L… | declined: the release-notes page carries the 6.4.11-sp1 note on a CVE published 2026-12-11, so it cannot be the visible "Page updated on October 29" state; the JSON-LD dateModified 2026-12-02 is the only stamp consistent with the cited text, and the…
- 23. F4 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Superseded by this fire's own section. MSRC revision 2 (2026-12-11): 'In the Security Updates table, added Microsoft Visual Studio 2017 version 15.9, ... 2019 version 16.11, ... 2022 version 17.14, and ... 2026 versions 18.11 and 18.13'. T… | applied: "lists only the out-of-band Windows updates" reworded to include the revision-2 Visual Studio updates in the summary, immediate action and action, fields extended in the fire's record.
- 24. F11 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The record summary narrates two changes that the '## Update' section does not state: the request shapes to hunt and 'no evidence on disk' appear only in the Detection line edited in the main body. The section instead carries the impact lis… | applied: record summary rewritten to what the section states.
- 27. F16 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: (low confidence) Unauthenticated RCE (CVSS 9.8) on a public-facing CMS, vendor wording 'critical ... Apply the service pack as soon as possible', exploitation per ENISA EUVD, and Magnolia is a Basel-founded vendor whose own customer page s… | declined: exploitation rests on EUVD alone (EPSS 0.0 on the record) and the entry states that no site of the constituency is known to run it: doubt resolves to notable per the high bar.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The NetScaler entry now carries the Console bulletin CTX697402 (read fresh this fire: Critical, initial publication 2026-12-10, CVE-2026-141122 and CVE-2026-141123, NetScaler Console 14.1-74.36). Check the new cves[] rows, the added sources[] row, the summary, action and Exposure clauses against that page and CTX697390.
- Finding 22 (Magnolia source date) and 27 (Magnolia priority) were declined with a rebuttal, see Deltas.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
