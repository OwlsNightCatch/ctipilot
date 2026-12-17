# Brief verify.iter4.s5: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter4.s5.yaml. Write verification.iter4.s5.claims.yaml, verification.iter4.s5.findings.yaml and verification.iter4.s5.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter4.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md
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

- 13. F14 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) Barracuda's page says 'it does not remove files or configuration changes an attacker may already have made on an appliance'; the summary widens that to 'anything' (and 'made' to 'left'). The same wording sits in the Defend… | applied: Barracuda summary: files or configuration changes an attacker may already have made
- 14. F14 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) immediate_action carries the same widening of 'files or configuration changes an attacker may already have made on an appliance' (Barracuda) to 'anything'; use the page's scope. | applied: Barracuda immediate_action: same scope
- 15. F14 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) actions[1] repeats the widening of the page's 'files or configuration changes an attacker may already have made' to 'anything'; use the page's scope. | applied: Barracuda actions[1] and Defender takeaway: same scope
- 16. F3 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: (low confidence) the page says 'Customers who observe unexpected files, unexpected scheduled tasks, or unexplained gaps in appliance logs, or who believe their appliance may have been compromised, should contact Barracuda Support immediate… | applied: Barracuda Detection: customers who observe the signs contact Barracuda Support

## Notes from the main agent

- Redis page carries two states: the 16:14 UTC original post ("We will provide an update with instructions to update current APT keys") and the 18:00 UTC update line ("remove the old key and configure the replacement before your next install or update"). The entry follows the later line and says the secrets were "likely" obtained (Aikido's hedge). The keyring path, `rpm --import` and pin-or-mirror advice are StepSecurity's.
- F5 and CODESYS: source labels are publication dates (CCCS 2026-05-13, MSRC 2026-12-08 on the NemesIIS entry); a living page's change is named in prose ("Update 1 (2026-12-16) of its F5 advisory AV26-461"). No page names F5 16.1 as past end of technical support; the entry no longer says it. The 2026-10-21 F5 record summary is an earlier fire's append-only text and is a logged residual.
- FortiWeb moved to critical on CISA's KEV listing of 2026-12-16 (v4.95 class: unauthenticated management GUI, exploitation confirmed, no workaround listed). SAP stays `high` (NetWeaver AS ABAP is outside the v4.95 class, declined three times) and Oracle stays `single-source` (declined).
- Barracuda: the vendor's Affected Products table is in the raw copy `eef4f661f0664475.html.txt`, not in the extract. The page says the patch was deployed to appliances with automatic patching on, not that this is the default.
- BACS: the report PDF's text is flattened (words split by spaces, "User - Agent s"); the User-Agent and egress passages are separate bullets.
- tl incident entry: the 20 Minutes article of 2026-12-16 dates the start to "Tuesday evening"; the entry carries no derived calendar date.
