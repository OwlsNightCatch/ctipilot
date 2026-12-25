**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T04:53:34Z · ended_at=2026-12-25T04:58:14Z · duration_seconds=280

## Verification report: 2026-12-25T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #3 (SEPPmail, 15.1.2.1): confirmed fixed; the notice names Hotfix 15.1.2.1 and the revision history dates it 2026-12-21 with no self-registration fix listed.
- #8 (SEPPmail, cloud in Exposure): confirmed fixed; 'keine akute Gefahr' and direct contact are on the cited notice.
- #5 (NFS2ROOT update): applied but incomplete; the Defender takeaway still says 20.04's 5.15 HWE kernel lacks a fix (F4), the 16.04 Legacy Support condition is missing and the vulnerable list reads as complete (F3).
- #17 (dbmilch, TSM release primary): confirmed; release read fresh with the pdf rung, date 23 December, quote verbatim.
- #18 (dbmilch, legacy system route): confirmed.
- #19 (dbmilch, logging claim): confirmed removed; 'limited traceability' wording matches the release.
- #23 (dbmilch, composition rationale): confirmed fixed.

### F3 Citation does not support the claim

#2 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim 5cb1b1b3ee, 279aaad948, bdc79af62b, 68425fa677 · "section: "generic 16.04 kernel (4.4.0-300.334), both with Ubuntu Pro"; cves[].fixed: "(both with Ubuntu Pro)"; actions[0]: "16.04 to 20.04 only with Ubuntu Pro""
  The cited page sets a further condition for 16.04: "Fixed in 4.4.0-300.334 (Fix available with Ubuntu Pro via Legacy Support add-on)". Ubuntu Pro alone does not deliver it, so a 16.04 operator with plain Pro would expect a kernel that is not offered. The record summary drops the Pro condition altogether ("so those NFS servers can be patched"). Fix: say 16.04 needs Ubuntu Pro with the Legacy Support add-on (section, cves[].fixed, action), and name the Pro condition in the record summary.
  class: fix

#3 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim cc03c4a82d · "linux-aws, linux-kvm and linux-lowlatency on 22.04 and linux-azure-nvidia on 24.04 are still listed vulnerable, so the port restriction stays on those"
  Reads as the whole list, but the page also marks 20.04 linux-aws-5.15 and linux-gcp-5.15 (the 5.15 cloud kernels) "Vulnerable", as well as 20.04 linux-intel-iotg-5.15, 22.04 linux-intel-iotg and linux-raspi, and more. Beside "a fixed 5.15 HWE kernel on 20.04" an AWS or GCP 20.04 NFS host looks done when it is not. The previous section said "among them"; this one dropped it. Fix: "among those still listed vulnerable are ..., and on 20.04 linux-aws-5.15 and linux-gcp-5.15".
  class: scope

#4 · 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions · claim d52cc1d1aa · "**Exposure:** Data stored in dbmilch, including names, contacts, milk volumes and payment and bank details; passwords are not affected"
  (low confidence) The page's customer letter is hedged: all data stored in dbmilch "könnten" (could) be affected, and whether any individual data left cannot be determined. Beside "passwords are not affected" the line reads as if the listed data were affected. Fix: "All data stored in dbmilch could be affected, including ...".
  class: modality

### F4 Unsupported / hallucinated facts

#1 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · "**Defender takeaway:** ... or Ubuntu's generic 18.04 LTS and later kernels already ship one (18.04 and 20.04 need Ubuntu Pro; 20.04's 5.15 HWE kernel lacks one)"
  Stale and now false: this fire's section and cves[].fixed say the 20.04 HWE 5.15 kernel is fixed, and https://ubuntu.com/security/CVE-2026-99362 lists "linux-hwe-5.15 | 20.04 LTS focal | Fixed in 5.15.0-217.227~20.04.1 (Fix available with Ubuntu Pro)". The takeaway line was not edited, so a 20.04 HWE operator is told no kernel exists. Fix: replace the parenthetical (18.04 and 20.04, HWE 5.15 included, need Ubuntu Pro) and, if 16.04 is added there, give it its Legacy Support add-on condition; declare the change in the record as body.
  class: fix

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 1)

Coverage: No missed angle assessed beyond this shard's entries (whole-run checks belong to s1).
Claims: 37 in scope, 37 with a verdict row (F3 6, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: "**Defender takeaway:** ... or Ubuntu's generic 18.04 LTS and later kernels already ship one (18.04 and 20.04 need Ubuntu Pro; 20.04's 5.15 HWE kernel lacks one)"
  summary: >-
    Stale and now false: this fire's section and cves[].fixed say the 20.04 HWE 5.15 kernel is fixed, and https://ubuntu.com/security/CVE-2026-99362
    lists "linux-hwe-5.15 | 20.04 LTS focal | Fixed in 5.15.0-217.227~20.04.1 (Fix available with Ubuntu Pro)". The takeaway line was not
    edited, so a 20.04 HWE operator is told no kernel exists. Fix: replace the parenthetical (18.04 and 20.04, HWE 5.15 included, need Ubuntu
    Pro) and, if 16.04 is added there, give it its Legacy Support add-on condition; declare the change in the record as body.
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: ["5cb1b1b3ee", "279aaad948", "bdc79af62b", "68425fa677"]
  url_or_quote: "section: \"generic 16.04 kernel (4.4.0-300.334), both with Ubuntu Pro\"; cves[].fixed: \"(both with Ubuntu Pro)\"; actions[0]: \"16.04 to 20.04 only with Ubuntu Pro\""
  summary: >-
    The cited page sets a further condition for 16.04: "Fixed in 4.4.0-300.334 (Fix available with Ubuntu Pro via Legacy Support add-on)".
    Ubuntu Pro alone does not deliver it, so a 16.04 operator with plain Pro would expect a kernel that is not offered. The record summary drops
    the Pro condition altogether ("so those NFS servers can be patched"). Fix: say 16.04 needs Ubuntu Pro with the Legacy Support add-on
    (section, cves[].fixed, action), and name the Pro condition in the record summary.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: "cc03c4a82d"
  url_or_quote: "linux-aws, linux-kvm and linux-lowlatency on 22.04 and linux-azure-nvidia on 24.04 are still listed vulnerable, so the port restriction stays on those"
  summary: >-
    Reads as the whole list, but the page also marks 20.04 linux-aws-5.15 and linux-gcp-5.15 (the 5.15 cloud kernels) "Vulnerable", as well as
    20.04 linux-intel-iotg-5.15, 22.04 linux-intel-iotg and linux-raspi, and more. Beside "a fixed 5.15 HWE kernel on 20.04" an AWS or GCP
    20.04 NFS host looks done when it is not. The previous section said "among them"; this one dropped it. Fix: "among those still listed
    vulnerable are ..., and on 20.04 linux-aws-5.15 and linux-gcp-5.15".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions
  claim_id: "d52cc1d1aa"
  url_or_quote: "**Exposure:** Data stored in dbmilch, including names, contacts, milk volumes and payment and bank details; passwords are not affected"
  summary: >-
    (low confidence) The page's customer letter is hedged: all data stored in dbmilch "könnten" (could) be affected, and whether any
    individual data left cannot be determined. Beside "passwords are not affected" the line reads as if the listed data were affected. Fix:
    "All data stored in dbmilch could be affected, including ...".
```

## Retro

The scope held only changed NFS claims, so the stale takeaway line showed only in the review view; a gate grep of a flavour or version that moved from unfixed to fixed across labelled lines would catch it.
The fresh pdf rung read the TSM release directly, so the brief's note that it resets direct fetches did not hold this pass.
