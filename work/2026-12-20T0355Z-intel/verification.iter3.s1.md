**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T05:03:43Z · ended_at=2026-12-20T05:06:57Z · duration_seconds=194

## Verification report: 2026-12-20T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 1. F8 (the 10 of 15 count and the five other CVEs): count fixed. The body now details 11 CVEs, says 'lists 15 CVEs, four of which are not detailed here', and the BSI page lists 15 ids with 142145, 142146, 154252 and 154254 the four undetailed. The new CVE-2026-142147 clause matches its page on CVSS 8.8, any authenticated domain user and no workaround, but drops the page's 'on one specific build' bound on the demonstrated code execution (new F3 on claim 267116fedc).
- 2. F14 (derived count 'authenticated'): partly fixed. The three-flaw clause now scopes to a low-privileged domain account and domain takeover, and CVE-2026-135115 is separated as local, matching the pages. The same summary sentence still says 'two more pre-authentication flaws hit domain controllers', which undercounts (CVE-2026-142149) and names no scope (new F14 on claim 85efbad1f8).
- 3. F8 (audit log levels in Detection): confirmed fixed. 'dsdb_audit and dsdb_group_audit, plus their JSON variants' matches the CVE-2026-125636 page, and the 8192, 512/516 and S-1-5-18 discriminators match the three pages.
- 4. F11 (duplicate sources[]): confirmed fixed. 13 sources[] records, one per URL.
- 5. F11 (interim measures cover CVE-2026-125632 only): partly fixed. actions[0] now says the measures limit CVE-2026-125632 only, which is right, but adds 'the AD DC flaws have no workaround', which CVE-2026-154253 (disable PKINIT) contradicts (new F14 on claim ed8e475924).

### F3 Citation does not support the claim

#3 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 267116fedc · "with code execution as root demonstrated together with a separate KDC memory-disclosure flaw"
  The page bounds the demonstration: https://www.samba.org/samba/security/CVE-2026-142147.html says 'Together with a separate memory disclosure issue in the handling of Kerberos addresses (CVE-2026-154254, fixed in the same release) the reporter demonstrated remote code execution as root on one specific build. As the KDC runs as root, remote code execution can't be excluded in general.' The clause drops 'on one specific build' and the 'can't be excluded' hedge, so it reads as a general demonstrated RCE. Restore the bound, e.g. 'code execution as root demonstrated on one specific build together with a separate KDC memory-disclosure flaw (CVE-2026-154254)'.
  class: modality

### F11 Editorial / less-is-more flags

#4 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim c8380fccb0 · "The Debian tracker lists bookworm as vulnerable with no fixed version"
  The Debian tracker page states no publication date and its status changes in place; the clause names the day only in the citation label. A status that can change reads 'as of <date>' in the prose (the summary and actions[0] do), so write 'The Debian tracker lists bookworm as vulnerable with no fixed version as of 2026-12-20'. Advisory only: the fresh read of the tracker this pass still shows bookworm vulnerable.
  class: date

### F14 Quantifier without source

#1 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 85efbad1f8 · "and two more pre-authentication flaws hit domain controllers"
  The count is the entry's own subset and names no scope, and it undercounts: CVE-2026-142149 (8.1) is also a pre-authentication flaw on domain controllers (https://www.samba.org/samba/security/CVE-2026-142149.html: 'An unauthenticated client can make the LDAP server of an Active Directory Domain Controller free memory twice'; 'No credentials are needed'), and the entry's own body covers it in its second paragraph. Pre-auth DC flaws in the entry besides CVE-2026-135113 are 142149, 120375 and 154253, so 'two more' is wrong. Scope the clause as the body does ('two more pre-authentication denial-of-service flaws rated 7.5, CVE-2026-120375 and CVE-2026-154253') or say 'three more' and drop the number.
  class: count

#2 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim ed8e475924 · "which limits CVE-2026-125632 only: the AD DC flaws have no workaround."
  A universal over the AD DC flaws that the entry's own body contradicts: CVE-2026-154253 is an AD DC flaw (Heimdal KDC with PKINIT enabled) whose page gives a workaround ('Disable PKINIT in the KDC (remove "enable-pkinit = yes" from the [kdc] section of the krb5.conf of the KDC and restart Samba). This breaks smart card logons.'), and the body says 'disabling PKINIT is the workaround'; CVE-2026-135115 (AD DC takeover, local) also has a sysctl workaround on its page. The 'no workaround' pages are CVE-2026-135113, 142149, 125636, 135112, 142144, 142147 and 120375. Narrow to 'the AD DC LDAP and account-creation flaws (CVE-2026-135113 and the others) have no workaround' or name the CVEs.
  class: actions

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 1)

Coverage: no missed angle found (post-fix pass, whole-run checks not run)
Claims: 40 in scope, 40 with a verdict row (F14 2, F3 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "85efbad1f8"
  url_or_quote: "and two more pre-authentication flaws hit domain controllers"
  summary: "The count is the entry's own subset and names no scope, and it undercounts: CVE-2026-142149 (8.1) is also a pre-authentication flaw on domain controllers (https://www.samba.org/samba/security/CVE-2026-142149.html: 'An unauthenticated client can make the LDAP server of an Active Directory Domain Controller free memory twice'; 'No credentials are needed'), and the entry's own body covers it in its second paragraph. Pre-auth DC flaws in the entry besides CVE-2026-135113 are 142149, 120375 and 154253, so 'two more' is wrong. Scope the clause as the body does ('two more pre-authentication denial-of-service flaws rated 7.5, CVE-2026-120375 and CVE-2026-154253') or say 'three more' and drop the number."
- code: F14
  category: quantifier-without-source
  class: actions
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "ed8e475924"
  url_or_quote: "which limits CVE-2026-125632 only: the AD DC flaws have no workaround."
  summary: "A universal over the AD DC flaws that the entry's own body contradicts: CVE-2026-154253 is an AD DC flaw (Heimdal KDC with PKINIT enabled) whose page gives a workaround ('Disable PKINIT in the KDC (remove \"enable-pkinit = yes\" from the [kdc] section of the krb5.conf of the KDC and restart Samba). This breaks smart card logons.'), and the body says 'disabling PKINIT is the workaround'; CVE-2026-135115 (AD DC takeover, local) also has a sysctl workaround on its page. The 'no workaround' pages are CVE-2026-135113, 142149, 125636, 135112, 142144, 142147 and 120375. Narrow to 'the AD DC LDAP and account-creation flaws (CVE-2026-135113 and the others) have no workaround' or name the CVEs."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "267116fedc"
  url_or_quote: "with code execution as root demonstrated together with a separate KDC memory-disclosure flaw"
  summary: "The page bounds the demonstration: https://www.samba.org/samba/security/CVE-2026-142147.html says 'Together with a separate memory disclosure issue in the handling of Kerberos addresses (CVE-2026-154254, fixed in the same release) the reporter demonstrated remote code execution as root on one specific build. As the KDC runs as root, remote code execution can't be excluded in general.' The clause drops 'on one specific build' and the 'can't be excluded' hedge, so it reads as a general demonstrated RCE. Restore the bound, e.g. 'code execution as root demonstrated on one specific build together with a separate KDC memory-disclosure flaw (CVE-2026-154254)'."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "c8380fccb0"
  url_or_quote: "The Debian tracker lists bookworm as vulnerable with no fixed version"
  summary: "The Debian tracker page states no publication date and its status changes in place; the clause names the day only in the citation label. A status that can change reads 'as of <date>' in the prose (the summary and actions[0] do), so write 'The Debian tracker lists bookworm as vulnerable with no fixed version as of 2026-12-20'. Advisory only: the fresh read of the tracker this pass still shows bookworm vulnerable."
```

## Retro

The scope listed 40 claims on one entry whose 13 cached pages total about 56 KB, so reading each page whole once was cheaper than per-claim greps.
No rating row was in the scope for this entry, so priority and classification were judged from the frontmatter and the pages without a claim row.
None further.
