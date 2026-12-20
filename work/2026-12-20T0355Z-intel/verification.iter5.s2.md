**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T05:17:20Z · ended_at=2026-12-20T05:20:58Z · duration_seconds=218

## Verification report: 2026-12-20T0355Z-intel (iter5.s2, role confirmation)

### F3 Citation does not support the claim

#1 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 146a114953 · "so where exploitation is suspected change the affected passwords, machine-account passwords and krbtgt twice"
  https://www.samba.org/samba/security/CVE-2026-125632.html says 'change the affected passwords, including the machine account passwords of domain controllers and, on Active Directory domains, the krbtgt password (twice)'. The entry drops both bounds: 'machine-account passwords' reads as every machine account, and 'krbtgt twice' loses 'on Active Directory domains'. Fix: 'the affected passwords, the domain controllers' machine-account passwords and, on AD domains, the krbtgt password twice'.
  class: scope

### F8 Needs more research

#2 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · "**Detection:** in SMB and RPC network telemetry, an anonymous IPC$ session that opens the svcctl pipe and repeats QueryServiceStatusEx. In the directory audit logs ..."
  The Detection line carries no telemetry for the headline pre-auth AD DC LDAP flaws although their advisories describe observable behaviour. CVE-2026-135113 page: 'This crashes the process, and it may allow the execution of code as root. The LDAP server processes are restarted after a crash, so an attacker can try again.' CVE-2026-142149 page: 'Every such request takes down one of the LDAP worker processes, so an attacker can keep the LDAP service unavailable by repeating it.' Add one cited clause naming repeated crashes and restarts of the AD DC LDAP worker processes (Samba process logs, core dumps) as the exploitation-attempt signal for CVE-2026-135113 and CVE-2026-142149.
  class: uncited

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 0)

Coverage: no missed angle found in shard s2 (the four CVEs the entry leaves undetailed, 142145 7.5, 142146 5.9, 154252 6.4, 154254 7.1, score below the detailed set; coverage_lookup shows a 2026-12-19 borderline-drop of CVE-2026-135113 alone, s1 to weigh under check 19)
Claims: 42 in scope, 42 with a verdict row (F3 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "146a114953"
  url_or_quote: "so where exploitation is suspected change the affected passwords, machine-account passwords and krbtgt twice"
  summary: "https://www.samba.org/samba/security/CVE-2026-125632.html says 'change the affected passwords, including the machine account passwords of domain controllers and, on Active Directory domains, the krbtgt password (twice)'. The entry drops both bounds: 'machine-account passwords' reads as every machine account, and 'krbtgt twice' loses 'on Active Directory domains'. Fix: 'the affected passwords, the domain controllers' machine-account passwords and, on AD domains, the krbtgt password twice'."
- code: F8
  category: needs-more-research
  class: uncited
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  url_or_quote: "**Detection:** in SMB and RPC network telemetry, an anonymous IPC$ session that opens the svcctl pipe and repeats QueryServiceStatusEx. In the directory audit logs ..."
  summary: "The Detection line carries no telemetry for the headline pre-auth AD DC LDAP flaws although their advisories describe observable behaviour. CVE-2026-135113 page: 'This crashes the process, and it may allow the execution of code as root. The LDAP server processes are restarted after a crash, so an attacker can try again.' CVE-2026-142149 page: 'Every such request takes down one of the LDAP worker processes, so an attacker can keep the LDAP service unavailable by repeating it.' Add one cited clause naming repeated crashes and restarts of the AD DC LDAP worker processes (Samba process logs, core dumps) as the exploitation-attempt signal for CVE-2026-135113 and CVE-2026-142149."
```

## Retro

Scope file listed only 42 claims for 13 pages; all cited advisories were small enough to read whole in three batched calls, which was cheaper than per-claim greps.
none beyond that
