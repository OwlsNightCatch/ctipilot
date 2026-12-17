# Brief verify.iter4.s6: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter4.s6.yaml. Write verification.iter4.s6.claims.yaml, verification.iter4.s6.findings.yaml and verification.iter4.s6.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter4.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter4.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, sources, sourcing_note, summary)
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields body, evidence, sources, sourcing_note)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:42:18Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 98 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 17. F3 2026-12-17/redis-development-systems-compromised-secret-dumping-github: (low confidence) The entry hedges only the first clause. Aikido's Summary section reads 'We assess that the workflows likely ran and that the threat actor likely obtained the secrets (see below)' and its description 'We assess credentials… | applied: Redis: likely obtained the secrets
- 24. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: The report (section 6, https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf) bounds the alert: 'Web-Anfragen von unbekannten externen IP-Adressen mit solchen HTTP-User-Agents sollten einen Alarm au… | applied: BACS: User-Agent alert bounded to web requests from unknown external IP addresses

## Notes from the main agent

- Redis page carries two states: the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line and says the secrets were "likely" obtained (Aikido's hedge). The keyring path, `rpm --import` and pin-or-mirror advice are StepSecurity's.
- F5 and CODESYS: source labels are publication dates (CCCS 2026-05-13, MSRC 2026-12-08 on the NemesIIS entry); a living page's change is named in prose ("Update 1 (2026-12-16) of its F5 advisory AV26-461"). No page names F5 16.1 as past end of technical support; the entry no longer says it. The 2026-10-21 F5 record summary is an earlier fire's append-only text and is a logged residual.
- FortiWeb moved to critical on CISA's KEV listing of 2026-12-16 (v4.95 class: unauthenticated management GUI, exploitation confirmed, no workaround listed). SAP stays `high` (NetWeaver AS ABAP is outside the v4.95 class, declined three times) and Oracle stays `single-source` (declined).
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract. The page says the patch was deployed to appliances with automatic patching on, not that this is the default.
- BACS: the report PDF's text is flattened (words split by spaces, "User - Agent s"); the User-Agent and egress passages are separate bullets.
- tl incident entry: the 20 Minutes article of 2026-12-16 dates the start to "Tuesday evening"; the entry carries no derived calendar date.
