**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:35:45Z · ended_at=2026-12-11T06:42:21Z · duration_seconds=396

## Verification report: 2026-12-11T0355Z-intel (iter7.s1, role post-fix)

### Deltas

- 5 run record PAN-OS update count: confirmed fixed (eleven update records plus two internal KEV-tag records, 13 updated ids, KEV window lists CVE-2026-0342 as an update record; duration 4463 s recomputed)
- 10 PAN-OS record type: confirmed fixed (PSIRT timeline row 2026-12-10 20:20Z clarifies the SSL decryption requirement, after discovered_at 2026-12-10T04:46:33Z; section, record summary, fields and updated_at agree)
- 11 IIS immediate_action title: confirmed fixed (complete any restart the package requires; Tenable says some hotpatch packages need none)
- 12 IIS hotpatch builds: confirmed fixed (KB5143587 title lists builds 26300.10187, 26200.10187, 26100.10187; KB5143588 title lists OS Build 26100.33922; both pages say no restart); the build pointers left to the Exposure line in actions[0] and immediate_action are a new F18 finding

### F18 Action-item discipline

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 35535e06d4 · "actions[0]: "Install the out-of-band Windows update (builds in the Exposure line) and restart every IIS server that needs it""
  The action sends the reader back into the body for the one thing it needs to be executable (which build is fixed), so it is not self-contained (F18 c). The Exposure line and cves[].fixed carry the builds. Fix: drop the pointer and say "Install the 2026-12-10 out-of-band Windows update for each IIS server's Windows release and restart it where the package needs one (Tenable notes some hotpatch packages do not)", keeping the NemesIIS clause.
  class: actions

#2 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 3cf9392b52 · "immediate_action: "Windows 11 per the Exposure line) and complete the restart today (the hotpatch packages need none, per Tenable: Server 2025 hotpatch build 26100.33922, Windows 11 hotpatch builds ending 10187)""
  The Windows 11 builds are left to the Exposure line (not executable without re-reading the entry, F18 c), and "per Tenable:" sits in front of build numbers Tenable does not print (its table lists only the KB numbers and says the hotpatch packages need no restart; the builds are on the two Microsoft Support KB pages, titles 'OS Builds 26300.10187, 26200.10187, and 26100.10187' and 'OS Build 26100.33922'). Fix: list the four Windows 11 builds (24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782, 26H2 10.0.26300.10251) in the action and move 'per Tenable' to the no-restart statement only.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 0)

Coverage: no missed angle found (Citrix CTX697390, three critical memory-safety or authentication flaws, 3 CVSS v4 9.3 to 9.4, no exploitation or proof of concept stated, stays a defensible borderline drop under the vulnerability bar; its table is readable through the extract reader now, the run record's unreadable remark referred to the first read)
Claims: 44 in scope, 44 with a verdict row (F18 2, ok 42)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 35535e06d4
  url_or_quote: "actions[0]: \"Install the out-of-band Windows update (builds in the Exposure line) and restart every IIS server that needs it\""
  summary: "The action sends the reader back into the body for the one thing it needs to be executable (which build is fixed), so it is not self-contained (F18 c). The Exposure line and cves[].fixed carry the builds. Fix: drop the pointer and say \"Install the 2026-12-10 out-of-band Windows update for each IIS server's Windows release and restart it where the package needs one (Tenable notes some hotpatch packages do not)\", keeping the NemesIIS clause."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 3cf9392b52
  url_or_quote: "immediate_action: \"Windows 11 per the Exposure line) and complete the restart today (the hotpatch packages need none, per Tenable: Server 2025 hotpatch build 26100.33922, Windows 11 hotpatch builds ending 10187)\""
  summary: "The Windows 11 builds are left to the Exposure line (not executable without re-reading the entry, F18 c), and \"per Tenable:\" sits in front of build numbers Tenable does not print (its table lists only the KB numbers and says the hotpatch packages need no restart; the builds are on the two Microsoft Support KB pages, titles 'OS Builds 26300.10187, 26200.10187, and 26100.10187' and 'OS Build 26100.33922'). Fix: list the four Windows 11 builds (24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782, 26H2 10.0.26300.10251) in the action and move 'per Tenable' to the no-restart statement only."
```

## Retro

The scope's pages block let one grep per page settle most claims; the PSIRT revision timeline sat only in the raw html.txt, not the extract, so the revision claim needed a second read.
none
