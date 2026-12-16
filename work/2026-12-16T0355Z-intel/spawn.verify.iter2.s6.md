# Brief verify.iter2.s6: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter2.s6.yaml. Write verification.iter2.s6.claims.yaml, verification.iter2.s6.findings.yaml and verification.iter2.s6.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter2.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter2.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields affected_products, entities, evidence, sources, body)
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

- 30. F14 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: FrenchBreaches (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo) also reports BTEE's own claims about the data: 'Dans son communiqué, BTEE SA indique que les données des autres organisations ... ap… | applied: 'the extent of the stolen data'
- 31. F4 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: the page says only 'Un registre de population comprenant les informations de 4 566 habitants'; 'commune' appears only in 'infrastructure commune' (shared infrastructure), and the owner of the register is not stated. Write 'a population reg… | applied: 'a population register'
- 32. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: the page says 'Les pirates ont annoncé une possible publication des données les 18 et 19 décembre 2026, sans que le calendrier exact de divulgation puisse être établi'; the summary drops 'possible' (the body keeps it). Write 'announced a p… | applied: summary 'announced a possible publication'
- 33. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: same dropped hedge: the page says 'une possible publication ... les 18 et 19 décembre 2026, sans que le calendrier exact de divulgation puisse être établi'. Write 'Ven0m announced a possible publication on 18 and 19 December 2026, exact ti… | applied: takeaway 'announced a possible publication ... exact timing unconfirmed'
- 34. F3 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: (low confidence) the page says 'gérer le risque animalier et analyser les collisions entre des aéronefs et des animaux'; 'bird' appears nowhere on it. Write 'collisions between aircraft and animals'. (The page also says 'spécialisée notamm… | applied: 'collisions between aircraft and animals'
- 35. F4 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: the page never characterises the developer's size (0 mentions of small, PME or equivalent) and does not name the developer; it says only 'd'autres clients de son développeur hébergés sur la même infrastructure'. Drop 'small'. | applied: 'small' dropped
- 42. F3 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: NCSC-NL (https://advisories.ncsc.nl/advisory?id=NCSC-2026-0568) says only 'Trellix heeft meerdere kwetsbaarheden verholpen in HX Console versie 10.0.5' and 'Trellix heeft een hotfix uitgebracht om de kwetsbaarheden in HX Console 10.0.5 te… | applied: summary reworded: NCSC-NL says multiple flaws in 10.0.5 fixed by a hotfix; the CNA records list 10.0.5 and all prior versions
- 43. F5 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: No cited page carries this (NCSC-2026-0568 and EUVD-2026-155649/-155651/-155652 contain no SSVC or CISA assessment); the same statement is repeated in summary and sourcing_note. It is true: I fetched https://raw.githubusercontent.com/cisag… | applied: the three CISA ADP records cited inline and added to sources[]; read from the cache
- 44. F16 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: (low confidence) The entry itself carries the exploited-in-the-wild, pre-auth, network-reachable status on a security-management console (EDR HX Console, CVSS 4.0 10.0), first reported 2026-12-14/15, with no default vendor mitigation; unde… | declined: exploitation is single-source (NCSC-NL, unnamed sources) against CISA's SSVC none, with no KEV listing and no constituency deployment shown, so exploited status at priority high holds
- 45. F11 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: coverage_lookup.py entity 'Trellix HX Console' resolves to registry key product:trellix-hx-console (and a prior-run DROPPED record on it), yet the entry's entities list is empty, so later updates and dedup by entity will not find it. Add t… | applied: product:trellix-hx-console added to entities
- 46. F11 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: Narrates how the entry handles the conflict between NCSC-NL and CISA's assessment (composition rationale); end the sentence after the two facts. | applied: sentence ends after the two facts
- 47. F11 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo: The update adds Schneider EcoSUI WebHMI to affected_products, and coverage_lookup.py resolves it to registry key product:schneider-electric-ecosui-webhmi, but entities was not extended (earlier updates of this entry added keys such as prod… | applied: product:schneider-electric-ecosui-webhmi added to entities

## Notes from the main agent

- Oracle CSPU page (cspudec2026.html) prints no release date; its footer says patches are released on the third Tuesday of each month, which is 2026-12-15, and Tenable's post says Oracle released it on December 15. The page's own metadata reads 2026-12-10 (pre-staging). The 2026-12-15 label stands.
- The three CISA ADP records cited by the Trellix entry are raw JSON files; their `dateUpdated` is 2026-12-15 and the SSVC `Exploitation` option reads none in each.
- The DrayTek 4.4.6.4 release note carries no date and is not cited; the entry says the fixed version rests on the repository and the VulDB relay.
- The Broadcom 39639 page prints Initial Publication Date 18 November 2026; the Java4shell entry's labels now read 2026-11-18. The Cisco static-credential advisory prints First Published 2026 July 29; the FMC entry's label now reads 2026-07-29.
- New entry this iteration: the Swiss wastewater plant entry (single 20 Minuten article of 2026-12-03, read fresh by the fire; routine incident floor, empty techniques[] by design).
