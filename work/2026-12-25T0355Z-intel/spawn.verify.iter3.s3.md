# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-25T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-25T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-25T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-25T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw.md
  - entries/2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned.md
  - entries/2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner.md
  - entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-25T0355Z-intel --diff --out work/2026-12-25T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, body, sources, summary)
- Run record: runs/2026-12-25/2026-12-25T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-25T0355Z-intel --pre-verify at 2026-12-25T05:01:29Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 5 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 60 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 36 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 18 page(s) mark none; 4 not in the cache
  - summary: 71 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-25T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-25T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner: (low confidence) The cited page says "Das Unternehmen informierte die Betroffenen direkt" (already done; "Das Unternehmen" can be read as SBB or RailAway), and the entry's other wire, blue News, names the sender: "RailAway a directement av… | applied: RailAway entry now says "RailAway has informed" and cites blue News
- 13. F11 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw: A password hash cannot be rotated and CleverReach already deleted the tokens ('Wir haben vorsorglich alle OAuth-Tokens gelöscht'). Write 'customers should change passwords and DKIM keys and reconnect integrations'. | applied: CleverReach headline: change passwords and keys
- 14. F11 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw: The record's name was changed to 'CleverReach breach' but the key, which also forms the entity page URL, still says 'data-theft', which the notice does not report. The record is new in this fire, so renaming it is cheap. | declined: registry keys are permanent; only the display name changed
- 18. F8 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: Iteration 1 fix only partly applied: the remediation says the unfixed stranger bug was added to summary and body, but the summary lacks it, so it reads as if only a contact or a compromised device can attack. Calif (https://calif.io/resear… | applied: Apple summary: which bug the statement covers
- 20. F11 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: The body never names the flaw, so 'it' has no antecedent (the preceding clause ends on 'network traffic'). Write 'ENISA's EUVD record gives the flaw, CVE-2026-114015, 8.1'. | applied: Apple: gives the flaw, CVE-2026-114015, 8.1

## Notes from the main agent

- TSM press release (dbmilch) resets direct fetches from this container: its text is at work/2026-12-25T0355Z-intel/tsm-press-release.txt (read via WebFetch plus pdftotext).
- https://api.adoptium.net/v3/info/available_releases serves Adoptium's offline notice with HTTP 403: read the body with curl.
- Findings 47 and 56 were declined: the gate's shared-product dedup check requires the references[] entry. Do not re-raise unless the older entry is wrong for that purpose.
