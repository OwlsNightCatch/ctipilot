**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T06:07:15Z · ended_at=2026-12-10T06:14:49Z · duration_seconds=454

## Verification report: 2026-12-10T0355Z-intel (iter6.s2, role post-fix)

### Deltas

- 1. NemesIIS actions[1]: confirmed fixed. The w3wp.exe hunting tail is gone; the remaining text is the key and secret rotation, which CERT-EU states ('rotate ASP.NET machine keys, as well as connection-string passwords and other secrets ... readable by the application pool').
- 5. Exchange OWA: partly fixed. Body, actions[0] and the Update section match the fresh blog read (Updated Dec 08, 2026, Version 9.0: EOMT.ps1 -CVE 'CVE-2026-145693') and the KEV dateAdded 2026-12-07 holds; the fix introduced a new F9 because MSRC's page (last revised 2026-12-06) still says 'specifying CVE-2026-42897' and the entry does not say the two Microsoft pages differ.
- 6. FortiManager actions[1]: confirmed fixed. Only actions[0] remains and it does not restate the Detection paragraph or the compromise check.

### F9 Surface contradiction

#1 · 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · "actions[0]: 'run the Exchange on-premises Mitigation Tool with its -CVE parameter set to CVE-2026-145693'; body: 'the Exchange on-premises Mitigation Tool is run on each non-Edge server with `-CVE CVE-2026-145693`'"
  The Exchange Team blog (Updated Dec 08, Version 9.0) gives `.EOMT.ps1 -CVE 'CVE-2026-145693'`, but the MSRC guide the entry cites throughout and names as primary (fresh read this iteration, last revised 2026-12-06, Revisions lists only '1 2026-12-06: Information published') still says 'apply the mitigation manually using the Exchange on-premises Mitigation Tool (EOMT), specifying CVE-2026-42897 as described in the mitigation instructions'. The entry silently follows the blog and its Update section never says Microsoft's two pages now differ. Fix: state in the body or Update section that MSRC's guide (last revised 2026-12-06) still names CVE-2026-42897 while the revised blog gives -CVE CVE-2026-145693, and that the latest EOMT is the one to use.
  class: revision

### F11 Editorial / less-is-more flags

#3 · 2026-11-25/greynoise-gt13-check-point-management-servers · "updates[0].summary: 'GreyNoise's post also lists CVE-2025-5777 (Citrix NetScaler), CVE-2024-21893 (Ivanti), CVE-2026-41089 (Windows NetLogon) and CVE-2026-98432 (Linux IPv4 use-after-free) among the flaws GT13 used or attempted to exploit, without saying which succeeded.'"
  The record summary omits the section's second sentence (for CVE-2026-98432 the actor ran a script to check for the bug and then tried to drop IPv4 packets with IP options using nftables to protect its relay), so the summary states less than the section (check 10d). Add a clause or trim the section.

### F14 Quantifier without source

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim e5e70faddf · "'Huntress counts 2,261 hosts with exploitation activity as of 2026-12-10 02:30 UTC; at 2026-12-09 21:00 UTC most had only been probed to confirm code execution, a minority had web shells, credential theft attempts and cryptominers, and a few hands-on-keyboard activity'"
  (low confidence) 'most' has the 2,261 hosts as antecedent, but Huntress's breakdown is Update #2 for the population at 21:00 UTC: 'As of December 9 at 21:00 UTC, we have seen more than 1,579 servers in about 1,437 organizations ... most of the compromised servers have only been probed so far. A minority of servers saw follow-on activity'. The 2,261 figure (Update #3) carries no breakdown. Name the 1,579-server population for the breakdown clause.
  class: count

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 2)

Coverage: no missed angle found (the whole-run checks 19 and 20 belong to shard s1)
Claims: 45 in scope, 45 with a verdict row (F14 1, ok 44)

### Findings summary (machine-readable)

```yaml
- code: "F9"
  category: "surface-contradiction"
  class: "revision"
  entry: "2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693"
  url_or_quote: "actions[0]: 'run the Exchange on-premises Mitigation Tool with its -CVE parameter set to CVE-2026-145693'; body: 'the Exchange on-premises Mitigation Tool is run on each non-Edge server with `-CVE CVE-2026-145693`'"
  summary: "The Exchange Team blog (Updated Dec 08, Version 9.0) gives `.EOMT.ps1 -CVE 'CVE-2026-145693'`, but the MSRC guide the entry cites throughout and names as primary (fresh read this iteration, last revised 2026-12-06, Revisions lists only '1 2026-12-06: Information published') still says 'apply the mitigation manually using the Exchange on-premises Mitigation Tool (EOMT), specifying CVE-2026-42897 as described in the mitigation instructions'. The entry silently follows the blog and its Update section never says Microsoft's two pages now differ. Fix: state in the body or Update section that MSRC's guide (last revised 2026-12-06) still names CVE-2026-42897 while the revised blog gives -CVE CVE-2026-145693, and that the latest EOMT is the one to use."
- code: "F14"
  category: "quantifier-without-source"
  class: "count"
  entry: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
  claim_id: "e5e70faddf"
  url_or_quote: "'Huntress counts 2,261 hosts with exploitation activity as of 2026-12-10 02:30 UTC; at 2026-12-09 21:00 UTC most had only been probed to confirm code execution, a minority had web shells, credential theft attempts and cryptominers, and a few hands-on-keyboard activity'"
  summary: "(low confidence) 'most' has the 2,261 hosts as antecedent, but Huntress's breakdown is Update #2 for the population at 21:00 UTC: 'As of December 9 at 21:00 UTC, we have seen more than 1,579 servers in about 1,437 organizations ... most of the compromised servers have only been probed so far. A minority of servers saw follow-on activity'. The 2,261 figure (Update #3) carries no breakdown. Name the 1,579-server population for the breakdown clause."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-11-25/greynoise-gt13-check-point-management-servers"
  url_or_quote: "updates[0].summary: 'GreyNoise's post also lists CVE-2025-5777 (Citrix NetScaler), CVE-2024-21893 (Ivanti), CVE-2026-41089 (Windows NetLogon) and CVE-2026-98432 (Linux IPv4 use-after-free) among the flaws GT13 used or attempted to exploit, without saying which succeeded.'"
  summary: "The record summary omits the section's second sentence (for CVE-2026-98432 the actor ran a script to check for the bug and then tried to drop IPv4 packets with IP options using nftables to protect its relay), so the summary states less than the section (check 10d). Add a clause or trim the section."
```

## Retro

Reading each cited page once with a multi-term grep covered most of the 45 claims; the raw FortiGuard HTML carries the CVE ids that the cached extract drops, which the scope's mentions note ('the raw page has 2') pointed to.
The scope's passages for the KEV claim pointed to a different record (Ping IDM) in the CISA feed; a claim naming a CVE could carry the passage window around that CVE id, as the cves[] rows do.
none beyond that: the post-fix scope was proportionate.
