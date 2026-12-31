**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:48Z · ended_at=2026-12-31T08:05:03Z · duration_seconds=855

## Verification report: 2026-12-27T1406Z-audit (iter2.s5, role post-fix)

### Deltas

- #14 CWP sourcing_note: confirmed fixed (the 0.9.8.1225 changelog of 06/05/2026 names no SQL injection).
- #15 CWP CVSS: confirmed fixed (CCB cited on the sentence, CWE-89 and 9.8 vector; the 4.0 score dropped).
- #16, #17 CWP: confirmed fixed (narration and pipeline sentence cut).
- #18 CWP action: confirmed fixed (names the WAF or database query log).
- #19 iCagenda: confirmed fixed (SP Page Builder and Page Builder CK names cut).
- #42 LiteLLM: confirmed fixed ('likely a workflow-engine authentication bypass').
- #43 LiteLLM record summary: confirmed fixed (RAGFlow SSRF-style point included).
- #44 DGFiP: confirmed fixed (the substitute-teacher sentence is gone).
- #45 DGFiP 'teacher unions': declined, carried forward; not re-raised.
- #62, #63, #64 Xen Orchestra: confirmed fixed (poc-public off CVE-2026-91974, xo.getAllObjects clause added, edit narration cut).
- #128, #129, #134, #135, #136, #146 Retelit: confirmed fixed (conflict stated, IrpiMedia cited, uncited and gloss sentences removed or cited).
- Iteration 1 fixes on the scope entries (BeyondTrust citation split, Abacus login wording, NemesIIS and Elementor wording, Drupal narration, HUG shared-service modality): confirmed; the BeyondTrust split left '4.0' under The Hacker News (see F3).

### F3 Citation does not support the claim

#1 · 2026-12-31/geneva-university-hospitals-hug-storage-failure-takes · claim 4982114604 · "headline: 'one of two mirrored data centres half failed, and the switch to the second never happened'"
  HUG and RTS say only that the automatic switch was blocked (HUG: 'empêché le basculement automatique vers le centre de données de secours'; bluewin: 'la bascule ne s'est donc pas déclenchée'); no page says no switch of any kind happened, and 'half failed' reads as a measured share while the pages say a part of one storage system failed. Fix: 'one of two mirrored data centres partly failed, and the automatic switch to the second never triggered'.
  class: scope

#2 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · claim 3dc76088f5 · "CVE-2026-40138 and CVE-2026-40139 (both CVSS 4.0 9.2, CRITICAL) ... ([The Hacker News, 2026-07-07])"
  The citation split made this fire leaves the sentence cited to The Hacker News only, which prints 'CVSS score: 9.2' with no CVSS version. The version is on NCSC-CH's post ('CVSS4.0: 9.2 (CRITICAL)'). Fix: add the NCSC-CH citation to the score clause or drop '4.0'.
  class: cvss

### F5 Claims missing inline citation

#3 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim 9257cd7482 · "Windows 11 24H2 and 25H2 are only the versions this exploit checks for."
  The sentence follows the MSRC citation, which does not carry it; Check Point does ('explicit minimum-version check for Windows 11 build 26100 (24H2), with explicit support also for build 26200 (25H2)'). Fix: append the Check Point citation to the sentence.
  class: uncited

### F11 Editorial / less-is-more flags

#5 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · "must apply the April security rollup or upgrade to RS 25.3.3"
  BleepingComputer's vendor quote reads 'upgrade to RS 25.3.3 & above or PRA 25.3.3 & above'; the clause this fire added names RS only, though the same sentence gives 25.3.3 for RS/PRA. Write 'upgrade to 25.3.3'.

#6 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · "record 2026-12-31T07:44:21Z summary (fields actions, body, cves, headline)"
  The record summary states only the update scope, while the section also says a victim's cloud audit logs do not show MISTPEN's traffic and that Check Point reports targeting in France and Germany but describes one compromised organisation, and the headline changed for that. Add the targeting-versus-compromise point to the summary.

#7 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "## Update — 2026-12-31T07:44:21Z (both paragraphs)"
  Neither paragraph is a development: MSRC has listed 4.7.4152.0 since 12-08 (it completes the entry's own version list, which is a correction), and the DOTComm chief's NemesIIS statement that WOWT reports is the one the 12-19 section already cites from KMTV, with the ransomware itself already recorded from Nebraska Examiner. Make the record a correction and cut the Omaha paragraph and the summary's second sentence.

#8 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "url: https://wowt.com/2026/12/22/cyberattack-omaha-douglas-county-was-ransomware-attack-officials-say/ ... role: primary"
  This fire added a second role: primary record for a news outlet; the entry's primary is the MSRC advisory. Set role: corroborating.

#9 · 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync · "or "attach a document" form"
  (pre-existing) The quoted label is on no cached page of the entry; Patchstack writes 'attach a photo/ID/receipt' forms. Use Patchstack's wording or drop the quotation marks.

### F12 Single-source item without its flag

#4 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · claim 621a3b9143 · "verification: multi-source"
  (pre-existing) NCSC-CH, The Hacker News and BleepingComputer all restate BeyondTrust's one advisory BT26-03 (NCSC-CH: 'Primary: Vendor Advisory: .../bt26-03'), so one party looked. Set single-source with a sourcing_note naming the vendor advisory as relayed.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 6)

Coverage: no missed angle found (whole-run checks belong to s1)
Claims: 100 in scope, 100 with a verdict row (F12 1, F3 2, F5 1, ok 96)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/geneva-university-hospitals-hug-storage-failure-takes
  claim_id: "4982114604"
  url_or_quote: "headline: 'one of two mirrored data centres half failed, and the switch to the second never happened'"
  summary: "HUG and RTS say only that the automatic switch was blocked (HUG: 'empêché le basculement automatique vers le centre de données de secours'; bluewin: 'la bascule ne s'est donc pas déclenchée'); no page says no switch of any kind happened, and 'half failed' reads as a measured share while the pages say a part of one storage system failed. Fix: 'one of two mirrored data centres partly failed, and the automatic switch to the second never triggered'."
- code: F3
  category: claim-not-supported
  class: cvss
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  claim_id: "3dc76088f5"
  url_or_quote: "CVE-2026-40138 and CVE-2026-40139 (both CVSS 4.0 9.2, CRITICAL) ... ([The Hacker News, 2026-07-07])"
  summary: "The citation split made this fire leaves the sentence cited to The Hacker News only, which prints 'CVSS score: 9.2' with no CVSS version. The version is on NCSC-CH's post ('CVSS4.0: 9.2 (CRITICAL)'). Fix: add the NCSC-CH citation to the score clause or drop '4.0'."
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: "9257cd7482"
  url_or_quote: "Windows 11 24H2 and 25H2 are only the versions this exploit checks for."
  summary: "The sentence follows the MSRC citation, which does not carry it; Check Point does ('explicit minimum-version check for Windows 11 build 26100 (24H2), with explicit support also for build 26200 (25H2)'). Fix: append the Check Point citation to the sentence."
- code: F12
  category: single-source-flag-missing
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  claim_id: "621a3b9143"
  url_or_quote: "verification: multi-source"
  summary: "(pre-existing) NCSC-CH, The Hacker News and BleepingComputer all restate BeyondTrust's one advisory BT26-03 (NCSC-CH: 'Primary: Vendor Advisory: .../bt26-03'), so one party looked. Set single-source with a sourcing_note naming the vendor advisory as relayed."
- code: F11
  category: editorial-advisory
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  url_or_quote: "must apply the April security rollup or upgrade to RS 25.3.3"
  summary: "BleepingComputer's vendor quote reads 'upgrade to RS 25.3.3 & above or PRA 25.3.3 & above'; the clause this fire added names RS only, though the same sentence gives 25.3.3 for RS/PRA. Write 'upgrade to 25.3.3'."
- code: F11
  category: editorial-advisory
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  url_or_quote: "record 2026-12-31T07:44:21Z summary (fields actions, body, cves, headline)"
  summary: "The record summary states only the update scope, while the section also says a victim's cloud audit logs do not show MISTPEN's traffic and that Check Point reports targeting in France and Germany but describes one compromised organisation, and the headline changed for that. Add the targeting-versus-compromise point to the summary."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "## Update — 2026-12-31T07:44:21Z (both paragraphs)"
  summary: "Neither paragraph is a development: MSRC has listed 4.7.4152.0 since 12-08 (it completes the entry's own version list, which is a correction), and the DOTComm chief's NemesIIS statement that WOWT reports is the one the 12-19 section already cites from KMTV, with the ransomware itself already recorded from Nebraska Examiner. Make the record a correction and cut the Omaha paragraph and the summary's second sentence."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "url: https://wowt.com/2026/12/22/cyberattack-omaha-douglas-county-was-ransomware-attack-officials-say/ ... role: primary"
  summary: "This fire added a second role: primary record for a news outlet; the entry's primary is the MSRC advisory. Set role: corroborating."
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync
  url_or_quote: "or \"attach a document\" form"
  summary: "(pre-existing) The quoted label is on no cached page of the entry; Patchstack writes 'attach a photo/ID/receipt' forms. Use Patchstack's wording or drop the quotation marks."
```

## Retro

The spawn brief listed different entries (CWP, iCagenda, Xen and others) from the scope file (BeyondTrust, Lazarus, Abacus and others): briefs were written before the scope was regenerated, so both sets were read.
Regenerate the briefs in the same step as the scope files; it would have saved about a third of the reads.
Drupal pages are a client challenge in the cache, so their passages rest on a WebFetch of classic.drupal.org.
