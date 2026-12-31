**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:49Z · ended_at=2026-12-31T08:02:18Z · duration_seconds=689

## Verification report: 2026-12-27T1406Z-audit (iter2.s6, role post-fix)

### Deltas

- 21 (Elementor): confirmed fixed, the citation reads Patchstack 2026-08-19 and the page carries the second extension check.
- 60 and 61 (CODESYS product lists): confirmed fixed, the CODESYS advisory lists the products and both fixed versions; the citation label date is a new finding (F3).
- 65 (Drupal): confirmed fixed, the narrating sentence is gone; the correction section matches the advisory (10.6.24; the 11.3.x sentence stands under Drupal 11).
- 72 (CODESYS record summary): partly applied, VIVAVIS news now stated, the changed Limes counts are not (F11).
- 87, 88, 89, 90 (PHP): confirmed fixed against GHSA-658j, GHSA-6mvj and the ChangeLog.
- 91 and 92 (NemesIIS): confirmed fixed, no edit narration, the summary states 4.7.4152.0; Microsoft's update table (Server 2016 and 2019) and WOWT carry the shortened section.
- 117 (N-able): confirmed fixed, the wording reads and Huntress ties full control of user management to the CVE-2026-86206/86207 chain.
- 172 and 173 (F5): confirmed fixed.
- 174 (F5): new sentence started, but its SecurityOnline attribution is not supported (F3).
- 199 (DPRK): confirmed fixed, the sentence is cut and the action names the developers' own machines.

### F3 Citation does not support the claim

#1 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim 0f6cc20278, 41ab623d55, dda46fe3ea · "[CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf)"
  The advisory prints 'Published: 2026-11-30 Last Change: 2026-12-17' (version 2.0 of 2026-12-17). The three citations and the sources[] record this fire added carry the revision date as the label. Fix: label and sources[] date 2026-11-30, and name the revision of 2026-12-17 in the prose.
  class: date

#2 · 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce · claim 3025122066 · "As SecurityOnline describes it, the OAuth-profile request-handling logic writes attacker-influenced data into a heap allocation without validating its size, corrupting adjacent heap memory and ultimately hijacking control flow inside TMM"
  https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/ says only 'The system fails to validate memory boundaries during OAuth profile handling. Consequently, this memory corruption allows arbitrary code execution with elevated daemon privileges.' It has no attacker-influenced data, adjacent heap memory or control flow in TMM, and no other cached source of the entry does. This fire added the attribution (fix for 174). Fix: keep the attribution and use the page's words.
  class: attribution

### F11 Editorial / less-is-more flags

#3 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · "CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor SL runtimes now have a fix for CVE-2026-127148 as well. VIVAVIS has a fixpack for ACOS 750 release 9.x and names CU73x devices on release 5.x as affected."
  Delta 72 is half applied: the record summary now states the VIVAVIS news but not the changed Limes counts ('eleven of them published by CERT@VDE on November 24 and 30' became 'the first thirteen ... between 17 and 30 November', and the Borzacchiello credit was narrowed). Add one clause to the summary or leave as is.

#4 · 2026-12-31/hcl-domino-server-intrusion-a-java-remote-shell-run · "A rule on SHA-256 fails after a four-byte change."
  The Defender takeaway repeats what the body already says ('only the four bytes of its PE checksum changed ... Blocklists by SHA-256 miss it'). Fix: cut the sentence; the takeaway keeps the Authentihash step.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found
Claims: 100 in scope, 100 with a verdict row (F3 4, ok 96)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: ["0f6cc20278", "41ab623d55", "dda46fe3ea"]
  url_or_quote: "[CODESYS, 2026-12-17](https://api-www.codesys.com/fileadmin/user_upload/CODESYS_Group/Ecosystem/Up-to-Date/Security/Security-Advisories/Advisory2026-17_RTS-300.pdf)"
  summary: "The advisory prints 'Published: 2026-11-30 Last Change: 2026-12-17' (version 2.0 of 2026-12-17). The three citations and the sources[] record this fire added carry the revision date as the label. Fix: label and sources[] date 2026-11-30, and name the revision of 2026-12-17 in the prose."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce
  claim_id: "3025122066"
  url_or_quote: "As SecurityOnline describes it, the OAuth-profile request-handling logic writes attacker-influenced data into a heap allocation without validating its size, corrupting adjacent heap memory and ultimately hijacking control flow inside TMM"
  summary: "https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/ says only 'The system fails to validate memory boundaries during OAuth profile handling. Consequently, this memory corruption allows arbitrary code execution with elevated daemon privileges.' It has no attacker-influenced data, adjacent heap memory or control flow in TMM, and no other cached source of the entry does. This fire added the attribution (fix for 174). Fix: keep the attribution and use the page's words."
- code: F11
  category: editorial-advisory
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  url_or_quote: "CODESYS released version 4.24.0.0 on 2026-12-17, so the Linux, ARM and PLC-vendor SL runtimes now have a fix for CVE-2026-127148 as well. VIVAVIS has a fixpack for ACOS 750 release 9.x and names CU73x devices on release 5.x as affected."
  summary: "Delta 72 is half applied: the record summary now states the VIVAVIS news but not the changed Limes counts ('eleven of them published by CERT@VDE on November 24 and 30' became 'the first thirteen ... between 17 and 30 November', and the Borzacchiello credit was narrowed). Add one clause to the summary or leave as is."
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/hcl-domino-server-intrusion-a-java-remote-shell-run
  url_or_quote: "A rule on SHA-256 fails after a four-byte change."
  summary: "The Defender takeaway repeats what the body already says ('only the four bytes of its PE checksum changed ... Blocklists by SHA-256 miss it'). Fix: cut the sentence; the takeaway keeps the Authentihash step."
```

## Retro

Brief and scope file shard entries differently: Elementor, N-able, NemesIIS and Drupal are in this brief but have no claim rows here (deltas checked anyway); Cisco FMC, Rapid7, PK Softech and Grafana have rows here but are not in the brief.
Values the extract drops (the GHSA score) and revision dates used as citation labels (CODESYS PDF) cost extra reads; printing published and last-change dates for PDFs on the scope row would help.
