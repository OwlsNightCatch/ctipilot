**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:23:28Z · ended_at=2026-12-24T05:28:01Z · duration_seconds=273

## Verification report: 2026-12-24T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 1 (Movable Type F3, CVE-2026-139968 impact): confirmed fixed, 'could allow arbitrary code execution' matches mt-933.
- 3 (Movable Type F8, PowerCMS Cloud mitigation): confirmed fixed, 'disabled by 4 December' matches JVN47533099.
- 4 (Movable Type F11, suspicious requests): confirmed fixed.
- 5 (Movable Type F11, clause order): confirmed fixed, the PowerCMS clause now closes the takeaway.
- 9 (QEMU F3, sVirt scope): confirmed fixed, the limit is scoped to RHEL as Red Hat words it.
- 22 (Apple F11, record summary): confirmed fixed, the summary states only what the section states.
- 28 (Forgejo F11, sourcing_note): confirmed fixed.
- 29 (Forgejo F11, index rebuild tense): confirmed fixed, the condition reads in the present and matches the release notes.

### F11 Editorial / less-is-more flags

#1 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 2ea6792d72 · "on an unpatched host treat a successful mt-wizard.cgi request as possible command execution"
  The same entry's first action upgrades every host, and the flaw was attacked before the 2026-12-01 fix, so a reader running this log search afterwards finds no "unpatched host", while the request that matters is one made while the host was unpatched. Write "treat a successful mt-wizard.cgi request made while the host was unpatched as possible command execution".
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "2ea6792d72"
  url_or_quote: "on an unpatched host treat a successful mt-wizard.cgi request as possible command execution"
  summary: 'The same entry''s first action upgrades every host, and the flaw was attacked before the 2026-12-01 fix, so a reader running this log search afterwards finds no "unpatched host", while the request that matters is one made while the host was unpatched. Write "treat a successful mt-wizard.cgi request made while the host was unpatched as possible command execution".'
```

## Retro

The Huntress and MSRC pages needed a second targeted read for update boundaries; the scope passages pointed at the right windows otherwise.
fetch_source --grep piped into head raised BrokenPipeError on three pages and cost a re-read each; a bounded --max-matches option would avoid it.
