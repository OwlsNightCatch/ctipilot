**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:48:47Z · ended_at=2026-12-29T05:53:21Z · duration_seconds=274

## Verification report: 2026-12-29T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 12 (SonicWall summary): applied, the SSH-reachability condition is back and matches the advisory; the clause reads badly (F11 #2).
- 20 (Ansible takeaway): confirmed fixed against StepSecurity (keep synced caches, no re-download until affected versions are named).
- 21 (Ansible actions[0], roles): role-repository check confirmed against StepSecurity step 4; the same sentence's checksum fallback is not runnable against a git tag (F18 #1).
- 22 (Ansible actions[2]): confirmed fixed, doc fragments or filter plugins as on the page.
- 23 (Evidian older installs): confirmed fixed on action, summary, change line and section against Orange's fixed_versions.
- 26 (Ansible Detection): confirmed fixed, proxy view and CI monitor process view are separated and the hosts are on the page.
- 29 (Ansible summary date): confirmed fixed, forum update stamped 14:20 UTC 2026-12-28.
- 32 (PaperCut headline): confirmed fixed, 'reported' restored.

### F11 Editorial / less-is-more flags

#2 · 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api · claim 3b87055bcf · "It lets attackers read and change settings, maybe the OS too where SSH is reachable."
  "maybe the OS too" has no verb of its own, so it reads as "read and change the OS". The advisory (https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024) says "the attacker may be able to take control of the underlying operating system". Fix: "It lets attackers read and change settings and, where SSH is reachable, may let them take control of the operating system."

### F18 Action-item discipline

#1 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 3624dab8b1 · "compare collection archive SHA-256 checksums with those recorded at approval or, failing that, the publisher's git tag or release; where an unexplained difference ran"
  The fallback cannot be run as written: a git tag has no collection archive checksum to compare with. StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) compares files with a tag ("we compared every packaged file with the tagged source. All matched, except files that are generated at build time (MANIFEST.json, FILES.json)") and checksums only with a kept archive or a mirror copy ("If you kept the original .tar.gz, compare SHA-256 values directly"). Any mismatch a responder gets by hashing a tag-built archive feeds the next clause, host compromise and credential rotation. "where an unexplained difference ran" also loses its subject (Lava: "the systems where the collection ran"). Fix: "compare collection archive SHA-256 checksums with those recorded at approval; without one, compare the installed files with the publisher's git tag or release; where a collection with an unexplained difference ran, treat those hosts ...".
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found
Claims: 39 in scope, 39 with a verdict row (F18 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "3624dab8b1"
  url_or_quote: "compare collection archive SHA-256 checksums with those recorded at approval or, failing that, the publisher's git tag or release; where an unexplained difference ran"
  summary: 'The fallback cannot be run as written: a git tag has no collection archive checksum to compare with. StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) compares files with a tag ("we compared every packaged file with the tagged source. All matched, except files that are generated at build time (MANIFEST.json, FILES.json)") and checksums only with a kept archive or a mirror copy ("If you kept the original .tar.gz, compare SHA-256 values directly"). Any mismatch a responder gets by hashing a tag-built archive feeds the next clause, host compromise and credential rotation. "where an unexplained difference ran" also loses its subject (Lava: "the systems where the collection ran"). Fix: "compare collection archive SHA-256 checksums with those recorded at approval; without one, compare the installed files with the publisher''s git tag or release; where a collection with an unexplained difference ran, treat those hosts ...".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api
  claim_id: "3b87055bcf"
  url_or_quote: "It lets attackers read and change settings, maybe the OS too where SSH is reachable."
  summary: '"maybe the OS too" has no verb of its own, so it reads as "read and change the OS". The advisory (https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024) says "the attacker may be able to take control of the underlying operating system". Fix: "It lets attackers read and change settings and, where SSH is reachable, may let them take control of the operating system."'
```

## Retro

The review views and the per-page claim list made the walk quick; the scope file repeats long passages that the page read makes redundant.
cached <url> prints two paths, so a cat of its output fails until piped through head -1; one change: print the extract path alone.
