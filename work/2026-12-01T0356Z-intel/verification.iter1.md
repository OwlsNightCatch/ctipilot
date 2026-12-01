**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-01T04:47:33Z · ended_at=2026-12-01T05:02:14Z · duration_seconds=881

## Verification report — 2026-12-01T0356Z-intel (iteration 1)

Scope: 3 new entries, 1 updated entry (N-able N-central, record 2026-12-01T04:40:56Z), run record. Claim ledger: 81/81 claims answered (`verification.iter1.claims.yaml`; `claim_ledger.py --coverage 1` reports 0 missing). Every cited primary was re-read this iteration from a live fetch (Unit 42, CloudSEK, react.dev, CERT@VDE 169 and 171 raw HTML, Rapid7, ENISA EUVD for CVE-2026-127148 and CVE-2026-125958, N-able HF2/HF3 release notes) and matched the saved bodies. N-able's per-CVE rows were cross-checked against ENISA EUVD N-able CNA records (all 26 scores match) and the HF2/HF3 release-note CVE lists. Style, IOC, em-dash, workflow-vocabulary and classification/watchlist/org-triage checks passed on all four entries.

### Citation does not support the claim
- #1 (F3, low confidence) 2026-12-01/unit42-cyberav3ngers...: "Take every PLC, HMI and engineering workstation off public routing, use out-of-band management with multi-factor authentication where remote access is needed, and confirm controller logic matches a known-good copy ([Unit 42...])". Unit 42 recommends "Remove PLCs, HMIs and engineering workstations from public internet routing. Use out-of-band management with strict MFA controls"; no known-good-copy comparison. Split the sentence or move the citation.
- #2 (F3, low confidence) 2026-11-10/n-able... update section: "CVE-2026-129271, the patch-management local privilege escalation listed under Hotfix 3 ... ([Rapid7...])". Rapid7 says only "November 25, 2026: Rapid7 requests clarity on whether CVE-2026-129271 (Published Nov 17) is a duplicate of CVE-2026-125958". "Listed under Hotfix 3" is true per N-able's HF3 notes (CVE-2026-129271 N-central Patch Management Local Privilege Escalation) but is not on the cited page.
- #3 (F3, low confidence) 2026-12-01/react2keys...: Exposure "on 19.0 to 19.2.0" vs react.dev "versions 19.0, 19.1.0, 19.1.1, and 19.2.0" (fixed 19.0.1, 19.1.2, 19.2.1). The range includes fixed builds.

### Unsupported / hallucinated facts
- #4 (F4) 2026-12-01/unit42...: title "to reach internet-exposed PLCs with legitimate engineering software" and summary "reaching internet-exposed PLCs ... with legitimate engineering software". Unit 42: "The attacks connected to exposed PLCs, likely via standard engineering workstation software suites rather than custom malware." and services "could enable connections to exposed OT devices". Hedge dropped in the frontmatter (the body keeps "could").
- #5 (F4, low confidence) 2026-11-10/n-able... update section last sentence (uncited): "Until N-able names a fixed build, any N-central administrator account is a path to root on the appliance". Rapid7: PoC only against 2026.3.1.10; N-able "has not confirmed if remediation is available or not"; customers told to "contact their N-able support representative for further clarity on their exposure"; N-able CNA record EUVD-2026-122957: "This issue affects N-central: through 24.6.1". Exposure of current builds is unconfirmed; the sentence states it flat.

### Surface contradiction
- #6 (F9, low confidence) 2026-11-10/n-able... cves[CVE-2026-125958].affected: Rapid7 (PoC on 2026.3.1.10) vs N-able CNA via EUVD-2026-122957 ("through 24.6.1"). Sibling rows quote the CNA wording; this row silently follows Rapid7. Add a Contradiction line or the CNA wording.

### Needs more research
- #7 (F8, low confidence) 2026-12-01/codesys...: names VDE-2026-171 but not VDE-2026-170 (same day): CVE-2026-127167 (CVSS 3.1 7.2, authenticated high-privileged RCE, CmpLinuxRTDiag) and CVE-2026-127168 (4.3), Linux/QNX runtimes, same 4.24.0.0 fix date.

### Editorial / less-is-more flags (advisory)
- #8 (F11) unit42 entry sourcing_note: "that an earlier entry covers, which is why the claims are carried at this confidence" is store-pointer and composition rationale.
- #9 (F11) codesys entry sources[1] VDE-2026-171 role corroborating but carries no fact on CVE-2026-127148.
- #10 (F11) react2keys techniques[]: T1059.007 not mapped though CloudSEK says "Prototype pollution makes the server execute attacker JavaScript inside the live Node.js process".

### Checked and clean (no finding)
- Prior-iteration deltas: none (iteration 1).
- Update record 2026-12-01T04:40:56Z: section heading and `at` match; `updated_at` mirrors it; diff shows only cves, sources, evidence, updates, updated_at changed (matches `fields`); record summary equals the section; both Rapid7 evidence quotes are literal substrings; CVSS 7.5 (CVSS 4.0) matches Rapid7 and the N-able CNA record; main analysis is not contradicted (the Exposure line scopes to builds below 2026.4.1.39 and does not claim Hotfix 3 clears the new CVE).
- CODESYS: CVE-2026-127148 9.8 and the other CVE ids/scores confirmed in raw CERT@VDE HTML; ENISA CVSS 4.0 9.3 confirmed; fix versions and December 2026 plan confirmed; "says nothing about exploitation" holds.
- React2Keys: all counts, CT-log cadence, 3 percent, redirect-hop, SSH key and remediation statements match CloudSEK; CVSS 10.0, versions and framework list match react.dev. CVE-2025-55182 overlap with older store index is a distinct campaign, not a duplicate.
- Unit 42: all counts, dates, ports, Swiss host, Siemens statement match; registry alias additions on actor:cyberav3ngers verified; references[] targets exist.
- Run record: KEV rows (TYPO3 CVE-2026-125160, Rejetto CVE-2026-61500 dated 2026-11-30), backlog AIM row, rotation ids absent from sources.json, Patch Tuesday 2026-12-08, 3 new + 1 update counts all hold. (`completed: 04:55:00Z` and `duration_seconds: 3514` were written before verification finished; the main agent should refresh at finalisation.)
- Missed angles: checked BleepingComputer and The Hacker News feeds for 2026-11-30 to 2026-12-01; WP Rocket CVE-2026-125812, 1Password, Drupal, easyDNS, Turnitin are covered or dispositioned; RabbitMQ OAuth2 drop is defensible (non-default config, no exploitation). Coverage looks complete.
- Not flagged on judgement: CODESYS priority notable (pre-auth RCE with fix for Linux/PLC-vendor runtimes a month out makes interim network restriction the lever); `actions[]` on React2Keys and CODESYS are single concrete tasks.

### Verdict
NEEDS_FIXES (truth: 5, editorial: 2, advisory: 3)

### Findings summary (machine-readable)
See `work/2026-12-01T0356Z-intel/verification.iter1.findings.yaml`.
