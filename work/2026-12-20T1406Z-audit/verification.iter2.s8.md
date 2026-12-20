**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:14:33Z · ended_at=2026-12-20T17:25:02Z · duration_seconds=629

## Verification report: 2026-12-20T1406Z-audit (iter2.s8, role post-fix)

### Deltas

- 29 BTEE record summary: confirmed fixed; it states only 'The FMEP confirmed the attack on its IT provider in its own notice of 2026-12-16, without naming the provider', which the FMEP page (9 December attack, 14 December awareness, no provider named) carries.
- 38 DrayTek title/headline/summary: confirmed fixed; code execution, WAN interface and the 4.4.6.3 target are attributed to the since-removed repository (GitHub fresh read 404), T1190 only, Detection attributes the administrator-account action to the removed repository; surviving pages carry 'may be launched remotely', public exploit, 4.4.6.4.
- 46 DrayTek record summary: confirmed fixed; states up to 4.4.6.3, fixed in 4.4.6.4, CVSS 4.0 10.0 per NCSC Ireland and EUVD-2026-156454 (VulDB assigner), lower bounds were the repository's alone (EUVD lists only 4.4.6.0 to 4.4.6.3).
- 65 N-able citations: partly fixed; N-able Status now cited for Hotfix 4's date (published 2026-09-06T03:47Z) and Huntress for the third researcher, OffSeq for CVE/CWE/score, but 'wholly separate zero-day' is still cited to the N-able page, which says neither (see finding F3 acadf9f9ea).
- 68 N-able headline 'five weeks': confirmed fixed; Huntress dates Hotfix 1 to 2 August, N-able Hotfix 4 published 2026-09-06 (35 days), and the body says four hotfixes in five weeks.
- 69 N-able record summary: confirmed fixed apart from the F11 advisory (the push-scripts delta of the section is not in the record).
- 105 Citrix ICA and PCoIP sessions: confirmed fixed against CTX693420 ('terminate all active ICA and PCoIP sessions').
- 106 Citrix 'often' unprivileged: confirmed fixed ('These accounts are often unprivileged.').
- 107 Citrix summary attribution: confirmed fixed ('we find it likely ... a common and highly successful IAB'); the adjacent word 'mechanically identical' is a new F14 (page says 'mechanically similar').
- 110 Claris record summary: confirmed fixed; neither ENISA nor CISA gives a stable first-exploitation date, ENISA now 'Exploited since Dec 16, 2026' (fresh read equals cached), the earlier 'Nov 23, 2026' is in the previous revision of the entry's evidence.
- 111 Citrix EOL 12.1/13.0: confirmed fixed in cves[].affected, actions[0] and the section ('are now End Of Life (EOL) and are vulnerable').
- 115 Citrix record summary: confirmed fixed; keeps the reader-relevant deltas and matches the section.

### F3 Citation does not support the claim

#1 · 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain · claim acadf9f9ea · "On 2026-09-06 N-able published Hotfix 4 for a wholly separate zero-day ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/))"
  The N-able Hotfix 4 page carries the build, the 2026-09-06 date and CVE-2026-86218 'a critical-CVSS-rated vulnerability that could allow for pre-authenticated remote code execution ... responsibly disclosed by a third party'. It does not say 'zero-day' or 'separate/unrelated', and it states 'we have no confirmations that this vulnerability has been exploited in production environments'. The zero-day label and the 'unrelated to the previously disclosed CVEs' wording are Jason Murphy's, relayed by Huntress (the next clause). Drop 'wholly separate zero-day' from the N-able-cited clause (write 'for CVE-2026-86218') and attribute the zero-day and unrelated wording to Murphy via the Huntress cite.
  class: exploitation

### F11 Editorial / less-is-more flags

#3 · 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain · claim 57e7d0f4e1 · "No cited page names the actor or ransomware behind the August chain, so that attribution is withdrawn here."
  Two small points on the 2026-12-20T15:34:08Z correction. (1) The section's last sentence ('Huntress says an attacker with control of N-central can push new scripts and jobs to many or all managed endpoints') is a delta of the body (every endpoint narrowed to many or all) that the record summary does not state (10d, no less). (2) 'so that attribution is withdrawn here' narrates the edit and names no statement; state only the current fact ('No cited page names the actor or ransomware behind the August chain').

#4 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · "tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]"
  After the correction the title, headline and summary no longer assert code execution (NCSC Ireland and EUVD-2026-156454 say only 'stack-based buffer overflow ... The attack may be launched remotely'); the theme tag rce still does, and code execution now rests only on the removed repository the entry attributes it to. Consider dropping rce so the rendered tags agree with the narrowed claim.

### F14 Quantifier without source

#2 · 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725 · claim c1c809c266 · "Huntress reconstructed a single, mechanically identical intrusion chain across at least six unrelated organisations in H1 2026"
  Huntress writes 'a half-dozen incidents at unrelated organizations ... that were so mechanically similar that by the latest case we could predict the next artifact', and 'Not every victim experienced all seven beats' (itsecurityguru: 'a single, highly consistent attack chain'). 'Identical' is stronger than the page's 'similar'; use 'mechanically similar' (or 'highly consistent').
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found
Claims: 59 in scope, 59 with a verdict row (F14 1, F3 1, ok 55, unreadable 2)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  claim_id: "acadf9f9ea"
  url_or_quote: "On 2026-09-06 N-able published Hotfix 4 for a wholly separate zero-day ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/))"
  summary: "The N-able Hotfix 4 page carries the build, the 2026-09-06 date and CVE-2026-86218 'a critical-CVSS-rated vulnerability that could allow for pre-authenticated remote code execution ... responsibly disclosed by a third party'. It does not say 'zero-day' or 'separate/unrelated', and it states 'we have no confirmations that this vulnerability has been exploited in production environments'. The zero-day label and the 'unrelated to the previously disclosed CVEs' wording are Jason Murphy's, relayed by Huntress (the next clause). Drop 'wholly separate zero-day' from the N-able-cited clause (write 'for CVE-2026-86218') and attribute the zero-day and unrelated wording to Murphy via the Huntress cite."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725
  claim_id: "c1c809c266"
  url_or_quote: "Huntress reconstructed a single, mechanically identical intrusion chain across at least six unrelated organisations in H1 2026"
  summary: "Huntress writes 'a half-dozen incidents at unrelated organizations ... that were so mechanically similar that by the latest case we could predict the next artifact', and 'Not every victim experienced all seven beats' (itsecurityguru: 'a single, highly consistent attack chain'). 'Identical' is stronger than the page's 'similar'; use 'mechanically similar' (or 'highly consistent')."
- code: F11
  category: editorial-advisory
  entry: 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain
  claim_id: "57e7d0f4e1"
  url_or_quote: "No cited page names the actor or ransomware behind the August chain, so that attribution is withdrawn here."
  summary: "Two small points on the 2026-12-20T15:34:08Z correction. (1) The section's last sentence ('Huntress says an attacker with control of N-central can push new scripts and jobs to many or all managed endpoints') is a delta of the body (every endpoint narrowed to many or all) that the record summary does not state (10d, no less). (2) 'so that attribution is withdrawn here' narrates the edit and names no statement; state only the current fact ('No cited page names the actor or ransomware behind the August chain')."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912
  url_or_quote: "tags: [vulnerabilities, rce, pre-auth, poc-public, patch-available]"
  summary: "After the correction the title, headline and summary no longer assert code execution (NCSC Ireland and EUVD-2026-156454 say only 'stack-based buffer overflow ... The attack may be launched remotely'); the theme tag rce still does, and code execution now rests only on the removed repository the entry attributes it to. Consider dropping rce so the rendered tags agree with the narrowed claim."
```

## Retro

The DrayTek claims that rest on the removed repository can only be rowed 'unreadable'; the scope could mark claims whose sole page is a cached 404 so they are not pre-located as passages.
Passages for the Huntress and EUVD pages were reliable pointers; grepping each page once for all its claims covered the shard in about 20 calls.
none further
