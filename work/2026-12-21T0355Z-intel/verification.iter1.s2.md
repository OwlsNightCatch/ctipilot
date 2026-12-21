**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-21T04:25:05Z · ended_at=2026-12-21T04:29:23Z · duration_seconds=258

## Verification report: 2026-12-21T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim 58c6aa2e96 · "Customers of the IT provider behind the federation's member database are exposed as well: the federation, the commune of Liddes and the Great St Bernard tunnel operator have said they were affected"
  The cited blue News (Keystone-SDA) page ties only Liddes to the provider ('Auch die Gemeinde Liddes, die denselben Dienstleister nutzt'). For the tunnel operator it gives 'keine Folgen' and only the darknet site's claim of 'mehrere weitere Unternehmen ... Opfer derselben Attacke'; Cyberattaque.org (cached) puts the tunnel among 'victimes indirectes' only 'Selon Ven0m' and notes 'Aucune confirmation publique de l'incident par l'exploitant'. No page cited for the sentence says the tunnel operator is a customer of the federation's provider. Rewrite: Liddes (a customer of the same provider) and the federation said they were affected; the tunnel operator reports no consequences although the actors took its control-room e-mail address, and its link to the provider is the actors' claim.
  class: scope

### F8 Needs more research

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 7cceb1f365 · "For the late stage it lists an ESXi shell log showing the execInstalledOnly change and a sequence of vim-cmd power.shutdown calls across every powered-on VM"
  The new section's only detection content is last-stage (ESXi) while the cited Lupovis page's 'What should defenders look for?' lists earlier-stage behaviours a SOC with exposed IIS hosts could hunt: 'A Velociraptor service or MSI you did not deploy, especially on an IIS server', 'IIS requests matching the NemesIIS shape ... followed within minutes by an MSI install', 'Outbound connections from a DMZ web server to one external address on 80, 443 or 8443 that carry a SOCKS5 handshake rather than HTTP or TLS', and w3wp.exe spawning msiexec/rundll32. These are behaviours, not IOCs, and the section spends words on the victim's host inventory (174/19/23 hosts) instead. Swap the host-count sentence for the IIS-side and edge tells.

### F11 Editorial / less-is-more flags

#4 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 9990e75ebd · "Behind it the agent's host lists name 174 Windows hosts in a first wave, 19 more marked to protect last, 23 ESXi hosts, a Veeam backup server, a NAS, a vCenter, Hyper-V hosts and domain controllers"
  Inventory of an unnamed German victim's estate changes nothing a Swiss SOC does; the cited page supports it, but it is the least decision-relevant sentence of the section (see the F8 finding for what could replace it).

### F12 Single-source item without its flag

#2 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim f98ff4e3bc · "verification: multi-source; sourcing_note now: 'The federation's own notice and the statements of the Liddes commune and the tunnel operator, relayed by Keystone-SDA, are first-hand; ...'"
  The entry's title and lead paragraph (BTEE SA confirms an intrusion at its developer's infrastructure) still rest on BTEE's press release read only through one aggregator (FrenchBreaches 2026-12-15, whose 'Source' link points to its own blog). The previous sourcing_note said 'BTEE SA's statement is read through FrenchBreaches' report of it'; the rewrite drops that sentence while the value moves from single-source-victim to multi-source on Valais-side evidence. Keep multi-source if you judge the Valais statements decisive, but restore a clause in sourcing_note saying BTEE's own statement is read through FrenchBreaches only (the note is at two sentences, so fold it into the first).

### Verdict

NEEDS_FIXES (truth: 1, editorial: 2, advisory: 1)

Coverage: no missed angle found (shard s2 holds two updated entries only; whole-run checks 19 and 20 belong to shard s1)
Claims: 27 in scope, 27 with a verdict row (F12 1, F3 1, ok 25)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "58c6aa2e96"
  url_or_quote: "Customers of the IT provider behind the federation's member database are exposed as well: the federation, the commune of Liddes and the Great St Bernard tunnel operator have said they were affected"
  summary: "The cited blue News (Keystone-SDA) page ties only Liddes to the provider ('Auch die Gemeinde Liddes, die denselben Dienstleister nutzt'). For the tunnel operator it gives 'keine Folgen' and only the darknet site's claim of 'mehrere weitere Unternehmen ... Opfer derselben Attacke'; Cyberattaque.org (cached) puts the tunnel among 'victimes indirectes' only 'Selon Ven0m' and notes 'Aucune confirmation publique de l'incident par l'exploitant'. No page cited for the sentence says the tunnel operator is a customer of the federation's provider. Rewrite: Liddes (a customer of the same provider) and the federation said they were affected; the tunnel operator reports no consequences although the actors took its control-room e-mail address, and its link to the provider is the actors' claim."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "f98ff4e3bc"
  url_or_quote: "verification: multi-source; sourcing_note now: 'The federation's own notice and the statements of the Liddes commune and the tunnel operator, relayed by Keystone-SDA, are first-hand; ...'"
  summary: "The entry's title and lead paragraph (BTEE SA confirms an intrusion at its developer's infrastructure) still rest on BTEE's press release read only through one aggregator (FrenchBreaches 2026-12-15, whose 'Source' link points to its own blog). The previous sourcing_note said 'BTEE SA's statement is read through FrenchBreaches' report of it'; the rewrite drops that sentence while the value moves from single-source-victim to multi-source on Valais-side evidence. Keep multi-source if you judge the Valais statements decisive, but restore a clause in sourcing_note saying BTEE's own statement is read through FrenchBreaches only (the note is at two sentences, so fold it into the first)."
- code: F8
  category: needs-more-research
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "7cceb1f365"
  url_or_quote: "For the late stage it lists an ESXi shell log showing the execInstalledOnly change and a sequence of vim-cmd power.shutdown calls across every powered-on VM"
  summary: "The new section's only detection content is last-stage (ESXi) while the cited Lupovis page's 'What should defenders look for?' lists earlier-stage behaviours a SOC with exposed IIS hosts could hunt: 'A Velociraptor service or MSI you did not deploy, especially on an IIS server', 'IIS requests matching the NemesIIS shape ... followed within minutes by an MSI install', 'Outbound connections from a DMZ web server to one external address on 80, 443 or 8443 that carry a SOCKS5 handshake rather than HTTP or TLS', and w3wp.exe spawning msiexec/rundll32. These are behaviours, not IOCs, and the section spends words on the victim's host inventory (174/19/23 hosts) instead. Swap the host-count sentence for the IIS-side and edge tells."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "9990e75ebd"
  url_or_quote: "Behind it the agent's host lists name 174 Windows hosts in a first wave, 19 more marked to protect last, 23 ESXi hosts, a Veeam backup server, a NAS, a vCenter, Hyper-V hosts and domain controllers"
  summary: "Inventory of an unnamed German victim's estate changes nothing a Swiss SOC does; the cited page supports it, but it is the least decision-relevant sentence of the section (see the F8 finding for what could replace it)."
```

## Retro

Scope was small and fully cache-readable; the bluewin, 20min, Le Temps, FMEP and Lupovis bodies read whole in two calls.
The BTEE entry's FrenchBreaches pages were not in the cache (older run), so the unchanged BTEE claims and the T1657 basis needed one fresh read; listing uncached pages of rating claims in the scope would save that.
none
