# Fire review (tools/fire_review.py)

- 2026-12-20T0355Z-intel: 6 verifier iteration(s), first pass 17 (3 truth, 4 editorial, 10 advisory): scope 3, date 2, uncited 1, actions 1
  - restating fields, first-pass truth defects: 1 of 24 claims (4.2%), other claims 2 of 46 claims (4.3%)
  - unplaced: no committed list (before v4.154)
- 2026-12-21T0355Z-intel: 4 verifier iteration(s), first pass 10 (2 truth, 3 editorial, 5 advisory): scope 2, cited 1, actions 1, uncited 1
  - restating fields, first-pass truth defects: 1 of 15 claims (6.7%), other claims 1 of 42 claims (2.4%)
  - unplaced: no committed list (before v4.154)
- 2026-12-22T0355Z-intel: 3 verifier iteration(s), first pass 26 (11 truth, 6 editorial, 9 advisory): scope 7, modality 4, attribution 3, editorial 2, revision 1
  - restating fields, first-pass truth defects: 4 of 42 claims (9.5%), other claims 7 of 79 claims (8.9%)
  - unplaced: no committed list (before v4.154)
- 2026-12-23T0355Z-intel: 6 verifier iteration(s), first pass 68 (29 truth, 22 editorial, 17 advisory): scope 12, attribution 6, modality 6, fix 5, exploitation 5
  - restating fields, first-pass truth defects: 14 of 90 claims (15.6%), other claims 15 of 123 claims (12.2%)
  - unplaced: no committed list (before v4.154)
- 2026-12-24T0355Z-intel: 4 verifier iteration(s), first pass 84 (43 truth, 18 editorial, 23 advisory): modality 16, fix 8, scope 8, version 5, attribution 5
  - restating fields, first-pass truth defects: 25 of 114 claims (21.9%), other claims 17 of 135 claims (12.6%)
  - unplaced: no committed list (before v4.154)
- 2026-12-25T0355Z-intel: 4 verifier iteration(s), first pass 61 (23 truth, 20 editorial, 18 advisory): scope 12, exploitation 7, attribution 6, modality 6, version 5
  - restating fields, first-pass truth defects: 16 of 84 claims (19.0%), other claims 6 of 87 claims (6.9%)
  - unplaced: no committed list (before v4.154)
  - declined for the gate: #47 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned: the gate's dedup check requires a shared product entity to be declared in references[]; dropping it re-raises the warning
  - declined for the gate: #56 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december: same as 47: shared Debian and Ubuntu entities must be declared in references[]
- 2026-12-26T0355Z-intel: 8 verifier iteration(s), first pass 62 (18 truth, 29 editorial, 15 advisory): scope 10, actions 10, version 6, attribution 4, editorial 4
  - restating fields, first-pass truth defects: 9 of 117 claims (7.7%), other claims 8 of 118 claims (6.8%), sheet trial
  - unplaced: no committed list (before v4.154)
- 2026-12-27T0355Z-intel: 4 verifier iteration(s), first pass 28 (5 truth, 12 editorial, 11 advisory): editorial 5, scope 4, revision 2, actions 2, fix 1
  - restating fields, first-pass truth defects: 1 of 59 claims (1.7%), other claims 3 of 56 claims (5.4%), sheet trial
  - unplaced: no committed list (before v4.154)

## Window

First-pass classes: scope 58, modality 35, attribution 24, actions 23, version 21, editorial 19, fix 17, exploitation 17, date 14, uncited 7, count 5, revision 4, cvss 2, cited 1, unclassed 1
Restating fields, first-pass truth defects: 71 of 545 claims (13.0%), other claims 59 of 686 claims (8.6%). By field: Defender takeaway 9/90, Exposure 9/87, summary 12/82, Detection 12/76, actions 5/74, headline 12/67, title 10/57, Triage 1/8, immediate_action 1/4
Sheet trial: 2 fire(s), restating fields 10 of 176 claims (5.7%), other claims 11 of 174 claims (6.3%) (baseline 13.5% against 8.5% before the sheet): 3 more fire(s) before the exit rule applies

## Later passes: yield by scope reason

| Pass | In scope because | Earlier ok reads | Claims | Truth | Editorial | Truth rate |
|---|---|---|---|---|---|---|
| pass 2 | changed | 0 | 519 | 21 | 5 | 4.0% |
| pass 2 | class-sweep | 0 | 5 | 0 | 0 | 0.0% |
| pass 2 | class-sweep | 1 | 265 | 2 | 1 | 0.8% |
| pass 2 | random-sample | 0 | 1 | 0 | 0 | 0.0% |
| pass 2 | random-sample | 1 | 13 | 0 | 0 | 0.0% |
| pass 2 | remediated-entry | 0 | 2 | 0 | 0 | 0.0% |
| pass 2 | remediated-entry | 1 | 468 | 3 | 1 | 0.6% |
| pass 3+ | changed | 0 | 266 | 8 | 1 | 3.0% |
| pass 3+ | changed | 1 | 2 | 0 | 0 | 0.0% |
| pass 3+ | class-sweep | 0 | 1 | 0 | 0 | 0.0% |
| pass 3+ | class-sweep | 1 | 178 | 0 | 0 | 0.0% |
| pass 3+ | class-sweep | 2+ | 220 | 0 | 0 | 0.0% |
| pass 3+ | confirmation pass | 0 | 19 | 1 | 1 | 5.3% |
| pass 3+ | confirmation pass | 1 | 98 | 1 | 0 | 1.0% |
| pass 3+ | confirmation pass | 2+ | 528 | 3 | 1 | 0.6% |
| pass 3+ | fix-check pass | 0 | 61 | 0 | 1 | 0.0% |
| pass 3+ | fix-check pass | 1 | 11 | 0 | 0 | 0.0% |
| pass 3+ | fix-check pass | 2+ | 53 | 0 | 0 | 0.0% |
| pass 3+ | random-sample | 1 | 28 | 1 | 0 | 3.6% |
| pass 3+ | remediated-entry | 0 | 2 | 0 | 0 | 0.0% |
| pass 3+ | remediated-entry | 1 | 187 | 0 | 0 | 0.0% |
| pass 3+ | remediated-entry | 2+ | 259 | 0 | 0 | 0.0% |

Findings declined for the gate: 2 (each is a gate rule to fix or a finding the verifier got wrong)

## Outcomes

Latency: median 13.3 h from the CVE record's first published timestamp to discovered_at over 7 of 19 new critical and high entries. Slowest: 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (68 h), 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password (55 h), 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest (43 h). Left out: 7 without a CVE, 1 whose CVEs have no public record, 1 on the site before the record, 3 more than 168 h after it. Cost: 36 calls to the CVE API in 7 s
Latency, day precision (the old figure, steps of 24 h, printed for one release): median 28.6 h from event_date to discovered_at over 19 of 19 new critical and high entries. Slowest: 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip (964 h), 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (220 h), 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be (124 h)
Dropped first: 5 of 19 were dropped by an earlier fire first, by CVE:
- 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (CVE-2026-135113): 2026-12-19T0355Z-intel dropped it for: pre-auth heap overflow, but a domain controller is not internet-facing and no proof of concept exists. Reopen on a proof of concept or exploitation.
- 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (CVE-2026-138442): 2026-12-19T0355Z-intel dropped it for: hosted instances patched by the vendor, no KEV listing. Reopen on a KEV listing or self-hosted exploitation.
- 2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin (CVE-2026-128050): 2026-12-02T0355Z-intel dropped it for: Joomla core 5.4.12 and 6.2.2 CVE-2026-133347 (Moderate severity and probability, needs a usable gadget, no exploitation); Mirth Connect, Open Integration Engine
- 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password (CVE-2026-155101): 2026-12-24T0355Z-intel dropped it for: patch cycle. Reopen on exploitation or a public proof of concept (CERT-FR lists 8.0.29 and 9.0.3 as affected while the vendor lists them as fixed).
- 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (CVE-2026-94182): 2026-12-12T0356Z-intel dropped it for: no exploitation stated. Reopen on exploitation, a proof of concept or a KEV listing.

## Updates and the feed

7 returned to the feed, 1 quiet
- returned [update, exploited] 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce (high): Exploited in December: webshell files were stored, but not run, on two sites. Update to 1.56.2 and check upload folders for PHP files.
- returned [update, exploited] 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync (high): Exploited since 19 August. Upgrade to 4.2.2 and check the Elementor forms upload folder for PHP files.
- returned [update, action] 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (high): No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9.
- returned [update, priority] 2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated (high): Raised to high: NCSC-NL expects exploitation attempts on flaws that need no login. Upgrade ahead of the regular cycle.
- returned [update, exploited] 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no (high): CSIRT Italia reports active exploitation. Apply the Windows SMB mitigations now instead of waiting for the update.
- returned [update, fix] 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina (critical): Hotfix 15.1.2.2 is out and is the only version that closes the flaw. Install it, check its scan, then re-enable GINA.
- returned [update, affected] 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be (high): Self-hosted controllers are unaffected: only existing networks on ZeroTier-hosted controllers need to be recreated.
- quiet 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (notable): Ubuntu 26.10 now has a fix, 2.3-50ubuntu1.1, and 2.3-53.1 reached Debian testing and Kali rolling; a version-range check still flags the patched Ubuntu host.

## Word budget

New entries above a bound and inside the margin of 1.25: 3 of 12 (25%), past the margin: 0 of 12 (0%). Main analysis alone: 1 of 12 (8%) inside the margin, 0 of 12 (0%) past it, within 10% below it: 2 of 12 (17%)
The stage allowance (80 words for 4 Detection items or more): 2 of 12 (17%)
Parts inside the margin, by entries: sentence 2, detection-list 1, main 1
