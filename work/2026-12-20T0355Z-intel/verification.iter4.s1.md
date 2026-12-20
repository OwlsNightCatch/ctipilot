**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T05:10:31Z · ended_at=2026-12-20T05:13:44Z · duration_seconds=193

## Verification report: 2026-12-20T0355Z-intel (iter4.s1, role post-fix)

### Deltas

- 1 (F14 count/scope in summary): confirmed fixed. Summary now says three more pre-authentication flaws hit domain controllers. CVE-2026-142149, 120375 and 154253 pages each say an unauthenticated client or attacker. The four CVEs BSI lists that the entry does not detail (142145, 142146, 154252, 154254) are authenticated or man-in-the-middle, so no uncounted pre-auth DC flaw. Body scopes each count.
- 2 (F14 blanket no-workaround over AD DC flaws): confirmed fixed. actions[0] limits restrict anonymous and TCP 139/445 to CVE-2026-125632 and says CVE-2026-135113 has no workaround. The CVE-2026-154253 PKINIT workaround is stated in the body.
- 3 (F3 CVE-2026-142147 bound): confirmed fixed. The clause keeps 'demonstrated on one build together with a separate ... flaw'. Residual: 'KDC' before 'memory-disclosure flaw' is not on the cited page (low confidence finding).
- 4 (F11 Debian as-of date): confirmed fixed. Exposure line says 'as of 2026-12-20'. Fresh read of the tracker shows bookworm vulnerable, no fixed version, trixie and sid fixed.

### F3 Citation does not support the claim

#1 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim dd7ef0cede · "with code execution as root demonstrated on one build together with a separate KDC memory-disclosure flaw (https://www.samba.org/samba/security/CVE-2026-142147.html)"
  (low confidence) the cited page says only 'a separate memory disclosure issue in the handling of Kerberos addresses (CVE-2026-154254, fixed in the same release)' and does not place it in the KDC. The KDC placement is stated on the CVE-2026-154254 advisory ('crash the embedded Heimdal KDC ... used together with the heap overflow CVE-2026-142147 to execute code as root on the KDC'), which this clause does not cite. Drop 'KDC' before 'memory-disclosure flaw', or cite https://www.samba.org/samba/security/CVE-2026-154254.html.
  class: attribution

### Verdict

CLEAN

Coverage: no missed angle found (post-fix pass, whole-run checks not run)
Claims: 30 in scope, 30 with a verdict row (F3 1, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "dd7ef0cede"
  url_or_quote: "with code execution as root demonstrated on one build together with a separate KDC memory-disclosure flaw (https://www.samba.org/samba/security/CVE-2026-142147.html)"
  summary: "(low confidence) the cited page says only 'a separate memory disclosure issue in the handling of Kerberos addresses (CVE-2026-154254, fixed in the same release)' and does not place it in the KDC. The KDC placement is stated on the CVE-2026-154254 advisory ('crash the embedded Heimdal KDC ... used together with the heap overflow CVE-2026-142147 to execute code as root on the KDC'), which this clause does not cite. Drop 'KDC' before 'memory-disclosure flaw', or cite https://www.samba.org/samba/security/CVE-2026-154254.html."
```

## Retro

Scope file listed only 30 of 55 claims for this shard and no cves[] rows, so the CVE table was read from the entry and the advisories directly; fine at this size.
none
