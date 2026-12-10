# Brief verify.iter5.s2: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter5.s2.yaml. Write verification.iter5.s2.claims.yaml, verification.iter5.s2.findings.yaml and verification.iter5.s2.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter5.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter5.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md (update, fields actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title)
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields body, sources, techniques)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields affected_products, sources, body, entities)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:56:54Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 146 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: (low confidence) CERTFR-2026-AVI-1150 is a relay of the vendor bulletin: 'Se référer au bulletin de sécurité de l'éditeur pour l'obtention des correctifs (cf. section Documentation)' and its Documentation links 'Bulletin de sécurité Apereo… | applied: Apereo sourcing_note: "CERT-FR also published the September advisory" (CERTFR-2026-AVI-1150 relays the vendor bulletin).
- 15. F3 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: SpyCloud (https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/) says "The victims we can confirm with high confidence include the US Department of Agriculture (USDA)". The section keeps "confirms with high confidence… | applied: ARTEX record summary: "confirms with high confidence the Agriculture Department among the victims" (amend --summary-file).

## Notes from the main agent

- Iteration 4 fixes (15 findings, 13 applied, #9 Synology immutable-record residual declined): the dropped-hedge class (F3 modality) was swept on Cisco (title, headline, summary, immediate_action, body paragraph 1: "could let ... run commands as root"), FortiManager (clusterd clause "may allow", "Fortinet reports ... exploited"), Publica (section and record summary: "Publica currently assumes"), ARTEX record summary ("confirms with high confidence ... among the victims").
- TeamViewer: priority kept notable (doubt resolves to notable), the takeaway's "this week" replaced by the bulletin's "urges immediately", the KEV statement carries the 2026-12-09 catalogue date. Apereo sourcing_note: CERT-FR "also published" the advisory. NemesIIS Exposure attributes the product list to reports Huntress relays. Synology actions[1] removed (restated Detection). Run record gained a Source health line.
- verify_in_this_iteration: Cisco title, headline, summary, immediate_action and body paragraph 1; the FortiManager summary and immediate_action; the Publica section and record summary; the ARTEX record summary.
