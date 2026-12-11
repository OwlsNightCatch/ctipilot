# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter2.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (update, fields body, headline, sources, summary, title)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, headline, summary, title)
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:30:25Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 58 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 69 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Rapid7's post (https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/, modified 2026-12-07) says 'the vendor released N-central 2026.4 Hotfix 5 (version 2026.4.1.57), which… | applied: CVE-2026-125958 row: dropped "neither names a fixed build", fixed now names build 2026.4.1.57 per Rapid7 (passage re-read in the cached Rapid7 body)
- 3. F9 2026-08-15/france-dgfip-tax-authority-credential-intrusion: The newest section carries the CNIL's count of more than one million (Silicon.fr breaks it down as 352,926 + 251,143 e-contacts and 430,975 + 1,079 SPDC), but the unchanged main analysis still presents 678,000 as the established total ('th… | applied: DGFiP main analysis now says "the ministry's August count of 678,000", word count unchanged
- 4. F9 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) Silicon.fr says both 'La DGFIP n'a découvert l'attaque que par la revendication de l'attaquant, le 13 août' and, further down, that logs were analysed only on 12 August 'le jour où l'ANSSI l'a informée de la mise en vente… | applied: dropped the 2026-08-13 date from the Silicon.fr clause, which conflicts with the 12 August dates elsewhere
- 6. F18 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: The single action bundles the Defender takeaway (upgrade to Hotfix 5, Agents and Probes to 2026.4.1.40, Legacy API check) with the body's **Detection:** hunt for 4EverAble2Shell ('POST requests to the Axis endpoint /dms/services/ServerUI,… | applied: N-able action cut to the upgrade and the Legacy API check; the hunt and rationale stay in the body
- 7. F10 run-record: NCSC-CH (the home-region national CERT) published advisory 13337 on 2026-12-10 (https://security-hub.ncsc.admin.ch/#/posts/13337): FortiWeb 'Unauthenticated Admin Authentication Bypass', CVSS 9.8, 'Exploited according to Fortinet, not yet… | applied: new entry for FortiWeb CVE-2026-142383 carrying the Fortinet / NCSC-CH conflict (Known Exploited: No re-read through WebFetch), high, not tagged exploited
- 14. F5 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: The update adds cisa-kev to cves[CVE-2026-0342].status, but sources[] holds only the PSIRT page, which says 'exploit attempts on unpatched PAN-OS devices' and nothing on KEV. The fact is true (cisa-kev recipe: CVE-2026-0342 added 2026-12-1… | applied: PAN-OS: CISA alert added to sources[] and evidence[], cisa-kev tag added, record fields extended
- 15. F9 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: CISA added CVE-2026-0342 to KEV on 2026-12-10 (CISA alert; cisa-kev recipe), and this fire's update records it in cves[].status, so the reader-facing sourcing_note now contradicts the entry's own status badge and reads as stale. The NemesI… | applied: PAN-OS sourcing_note rewritten for the KEV listing

## Notes from the main agent

- Fortinet PSIRT FG-IR-26-280 (FortiWeb entry 2026-12-11/cve-2026-142383-...): the "Known Exploited: No" line and the acknowledgement panel are visible only through WebFetch (the trafilatura extract drops that info panel), so the cached body cannot confirm them. The entry states the conflict with NCSC-CH post 13337 and does not tag the CVE exploited. Read the PSIRT page with WebFetch and the outbound-links template for those lines.
- The IIS entry (CVE-2026-105519) was raised to priority critical after iteration 1 and is single-source (Microsoft); its watchTowr source was dropped because nothing cites it.
- Living pages already re-read this fire: Exchange Team post, Ubuntu CVE page for CVE-2026-99362, Xerox XRX26-016 and XRX26-022, Rapid7 N-able post, GTIG PLUME post. Use the cached copies unless the cached body lacks the passage.
- Three existing entries (PAN-OS CVE-2026-0342, FortiManager CVE-2026-147577, TeamCity CVE-2026-136858) gained a CISA KEV alert source, a cisa-kev tag, an evidence[] line and a rewritten sourcing_note this fire; check that each sourcing_note and the CISA line match the alert.
