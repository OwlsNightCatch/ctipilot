# Brief verify.iter6: cold-reader verification, iteration 6, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 6, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-16T0355Z-intel/scope.iter6.yaml. Write verification.iter6.claims.yaml, verification.iter6.findings.yaml and verification.iter6.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter6` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long.md
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md
  - entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 5.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T06:07:17Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 106 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 160 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F11 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long: (low confidence) The sourcing_note says the plant's 'operator type' is 'not stated', and 20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) only calls the source… | applied: Wastewater Exposure line reads "wastewater and other operators"; the operator type stays unstated.
- 4. F4 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: (low confidence) No cited page starts the exposure at the patch date: CTX697390 lists every SVM build before 14.1-73.64 and 13.1-64.43 as affected, and The Hacker News says only 'restrict access to the SVM management interface, and ensure… | applied: NetScaler SVM exposed class now bound to builds before 14.1-73.64 or 13.1-64.43 with the bulletin cited, no patch-date start.
- 5. F11 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: Advisory: the summary states the exploitation status with no 'as of' date (the body carries 'as of 2026-12-16'), and the CVE-2026-138254 clause drops the condition SA-2026-035 puts on the read ('a form field that a finisher option referenc… | partial: TYPO3 summary anchored "as of 2026-12-16"; the finisher-option condition stays in the Exposure line (summary word bound).
- 6. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: (low confidence) The summary states the advice as current and unconditional. The bulletin gives it in its 2026-12-07 and 2026-12-08 updates, 'Temporarily avoid automated upgrades of Terraform, providers, and other HashiCorp software while… | applied: HashiCorp summary carries the dated advice (2026-12-08) and "has not withdrawn that".
- 7. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The country-list half holds (the page's lists end 'among others' and 'and more'; Switzerland appears nowhere). The grammatical subject of 'its account' is The Hacker News, whose article does print infection counts: 'Huntre… | applied: Nemesis absence scoped to ESET's account as relayed by The Hacker News.
- 8. F16 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: (low confidence) The entry reports an unauthenticated network flaw on a security-management console that NCSC-NL says was exploited ('Uit betrouwbare bronnen is bekend dat deze kwetsbaarheden misbruikt waren') and that has no default vendo… | declined: Trellix stays high: exploitation is single-source (NCSC-NL, no named victim), CISA SSVC reads none, exposure depends on the console architecture; the sourcing note already carries that basis.
- 9. F3 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: (low confidence) The clause ends on the three vulnrichment records, which carry only the SSVC 'Exploitation: none' value (timestamps 2026-12-15T15:17Z) and never mention NCSC-NL; the first half (what the NCSC-NL advisory names or omits) is… | applied: Trellix clause cites the NCSC-NL advisory for what it names and omits.
- 10. F3 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo: (low confidence) The CSAF gives per-product mitigations: segmentation for the engineering-software products, 'Restrict HMI web-server access to trusted OT/management networks' only for GP6000 Advanced and GPW6000, and for GP-Pro EX and STW… | applied: Brotli mitigations worded as product-specific, such as segmentation and restricting HMI web-server access.
- 11. F11 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: The Defender takeaway allows waiting for 'the next change window' while actions[0] says 'Apply Trellix's hotfix ... now' on a flaw the entry itself reports as exploited and unauthenticated; align the urgency (drop 'before the next change w… | applied: Trellix takeaway urgency aligned with actions[0]: "now", no change window.
- 13. F11 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: The 2026-12-16 section also states a Conditional Access mitigation ('Customers using Conditional Access get an additional layer, because exploitation is then limited to connections the defined rules permit', cited to the bulletin, whose At… | applied: TeamViewer summary names the Conditional Access layer.
- 14. F11 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: A status that can change reads 'as of <date>' (check 8); the body line carries it ('as of 2026-12-16', and the KEV lookup of this pass reads catalogue 2026.12.15, CVE-2026-151937 not in KEV), the summary sentence does not; anchor it 'as of… | applied: DrayTek summary anchored "as of 2026-12-16".

## Notes from the main agent

- Iteration 5 fixes (remediation.iter5.txt, batch.11 and batch.12): NetScaler SVM exposed class now bound to builds before 14.1-73.64 or 13.1-64.43 and cited to CTX697390; TYPO3 summary anchored "as of 2026-12-16"; HashiCorp summary carries the 2026-12-08 advice dated and "has not withdrawn that" (summary held to 100 words); Nemesis absence scoped to ESET's account as relayed by The Hacker News; Brotli mitigations worded as product-specific; Trellix NCSC-NL clause cites the advisory and the takeaway reads "now"; TeamViewer summary names the Conditional Access layer; DrayTek summary anchored "as of 2026-12-16"; wastewater Exposure reads "wastewater and other operators"; registry Ven0m summary and the BTEE relation note say "possible publication" and no longer name a leak site.
- Declined with reasons in remediation.iter5.txt: Trellix priority stays high (single-source exploitation, SSVC none); the FMC 2026-09-16 label on the revision-table clause.
