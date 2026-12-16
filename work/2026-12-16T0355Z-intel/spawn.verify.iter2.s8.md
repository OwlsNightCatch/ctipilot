# Brief verify.iter2.s8: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter2.s8.yaml. Write verification.iter2.s8.claims.yaml, verification.iter2.s8.findings.yaml and verification.iter2.s8.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter2.s8` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter2.s8.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields actions, body, evidence, headline, summary)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:19:33Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 101 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 136 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 36. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: The 2026-12-15 bulletin update states for repositories only 'Based on this review, there was no evidence that any published release was compromised' (a review of commits and merges affecting main and release branches); 'did not identify ev… | applied: repository clause reworded to the page's finding (no evidence in its review of commits and merges that a published release was compromised; no evidence of tampering in the official release channels); re-read the bulletin
- 38. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: (low confidence) The bulletin dates only its update ('December 15, 2026 (05:33 UTC) ... We have fully restored service'), while the 2026-12-14 update expected return to service by 8pm Eastern on 2026-12-14; the day of the restoration itsel… | applied: summary and Exposure say HashiCorp said on 2026-12-15 it had restored the service; the bulletin dates only its update
- 40. F9 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: Supersession (check 10g): the Defender takeaway and the summary ('The bulletin states no exploitation, proof of concept or workaround, and none of the four is in CISA's KEV catalogue') were not read against the new section, which reports D… | applied: summary and takeaway now state the single unconfirmed Defused Cyber report and what an SVM-exposed reader does
- 41. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: Record summary states more than the 2026-12-16 section: the section carries the restoration, audit retention and hardening (credential rotation) but not the completed signing, repository and release checks, which sit in the revised main-an… | applied: record summary trimmed to what the section states

## Notes from the main agent

- Oracle CSPU page (cspudec2026.html) prints no release date; its footer says patches are released on the third Tuesday of each month, which is 2026-12-15, and Tenable's post says Oracle released it on December 15. The page's own metadata reads 2026-12-10 (pre-staging). The 2026-12-15 label stands.
- The three CISA ADP records cited by the Trellix entry are raw JSON files; their `dateUpdated` is 2026-12-15 and the SSVC `Exploitation` option reads none in each.
- The DrayTek 4.4.6.4 release note carries no date and is not cited; the entry says the fixed version rests on the repository and the VulDB relay.
- The Broadcom 39639 page prints Initial Publication Date 18 November 2026; the Java4shell entry's labels now read 2026-11-18. The Cisco static-credential advisory prints First Published 2026 July 29; the FMC entry's label now reads 2026-07-29.
- New entry this iteration: the Swiss wastewater plant entry (single 20 Minuten article of 2026-12-03, read fresh by the fire; routine incident floor, empty techniques[] by design).
