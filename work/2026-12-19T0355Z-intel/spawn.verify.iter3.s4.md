# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-19T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update internal, fields cves, evidence, sources)
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md (update, fields body, evidence, headline, sources, sourcing_note, summary, title)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:32:13Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 51 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 50 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 6 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-19T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-19T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 10. F3 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack: The single citation ending this chained sentence is Radio LFM of 2026-12-16, which carries only 'Cette situation est due à des mesures de protection prises à la suite d'une cyberattaque qui a ciblé certains serveurs de l'entreprise'. It pr… | applied: announcement-and-contact clause now cites blue News and Watson (both state the communiqué and that tl cannot yet contact those concerned); Radio LFM kept on the protective-measures clause only
- 12. F11 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: (low confidence) Red Hat's own CVE page data (access.redhat.com/security/cve/CVE-2026-127227, per-product package states) lists the fixed builds Red Hat build of Keycloak 26.4.19, 26.6.10 and Red Hat Single Sign-On 7.6.15 with state Fixed,… | applied: sourcing_note now says Red Hat's page data also lists the fixed builds

## Notes from the main agent

- Acronis advisory pages are client-rendered: `.extract.txt` is a JS shell, the readable copies are `quote-bodies/*.jina.txt`. The 2026-12-17 section now follows Help Net Security's 2026-12-16 read (1.9.3.1036, one high, five medium) and points to the 2026-12-19 update for the revised build 1.9.3.1039; the 2026-12-17 record summary is append-only and says 1.9.3.1036.
- 1Password: root-cause report is `b37218f7dddbfc57.extract.txt`, technical analysis `1d46e6945cb86e74.extract.txt`, the 2026-11-25 update post `2da10ebf7215a41b.extract.txt`. Check that each clause's citation is the page that states it (verifier statement: root-cause; SSO or emailed-code half, SCIM Bridge and Hosted Provisioning, notified by 2026-12-01: update post; CrowdStrike ongoing: root-cause).
