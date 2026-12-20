**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T05:27:35Z · ended_at=2026-12-20T05:29:02Z · duration_seconds=87

## Verification report: 2026-12-20T0355Z-intel (iter6, role fix-check)

### Deltas

- 1 (F3 krbtgt/machine-account bounds): confirmed fixed. The clause now names the domain controllers' machine-account passwords and, on AD domains, the krbtgt password twice, which matches the CVE-2026-125632 page ('including the machine account passwords of domain controllers and, on Active Directory domains, the krbtgt password (twice)'), with the 'where exploitation is suspected' hedge kept.
- 2 (F8 Detection telemetry): confirmed fixed. The new clause (repeated LDAP server process crashes and restarts on domain controllers) is carried by the CVE-2026-135113 page ('This crashes the process ... The LDAP server processes are restarted after a crash') and the CVE-2026-142149 page ('Usually this crashes the LDAP server process ... Every such request takes down one of the LDAP worker processes'); both cited, no new defect.

### Verdict

CLEAN

Coverage: no missed angle found (fix-check: whole-run checks not run)
Claims: 11 in scope, 11 with a verdict row (ok 11)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

none: the scope file carried every changed claim with its passage and the pages block named the cached bodies, so one read per page settled each claim.
