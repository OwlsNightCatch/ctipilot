**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:10:21Z · ended_at=2026-12-15T05:15:07Z · duration_seconds=286

## Verification report: 2026-12-15T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 2 (NemesIIS F8, SENTRON wording): confirmed fixed; the section now says Siemens added SENTRON Powermanager V8, V9 and V10 'to the list of affected products', which is the V1.2 revision-note wording on the SSA-774070 page; SiPass, SIPORT and Siveillance Video rows are not implied as absent.
- 6 (DEUTZ F3, Field Effect Wi-Fi keys): confirmed fixed; Field Effect lists stored Wi-Fi keys, Microsoft's list has none, and Field Effect says it 'has not determined ... whether the uploads are related to the malware'.
- 7 (DEUTZ F3, lower confidence): confirmed fixed; the sourcing_note puts the lower confidence on naming a specific framework, as Microsoft's page does.
- 8 (DEUTZ F14, takeaway scope): takeaway now reads 'review every host that ran it ... treat any that received the payloads as exposed', supported by Microsoft's 'Review devices that received the payloads'; actions[0] still says 'on every host found ... rotate', logged as a low-confidence F14.

### F3 Citation does not support the claim

#1 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim 28a51351be · "The updater pulls content from a non-vendor domain; Microsoft could not confirm which update script was compromised but names that update path as the likely one"
  The cited Microsoft page says only that the updater 'would periodically pull updates from a different domain' than the official deutz.com, and its IOC table says deutz-diagnose[.]de 'Also hosts the legitimate update service; domain-only matches need context'. No page calls it non-vendor (Field Effect, not cited on this clause, says it 'has not determined who operates it'). Reword to 'a different domain from the vendor's official site, which also hosts the legitimate update service'.
  class: scope

#2 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim ac2ee95e2d · "AWS, Git, vault, Kubernetes, Docker and npm credentials"
  (low confidence) Microsoft's list reads 'Amazon Web Services (AWS) and Git credentials, vault tokens, and Kubernetes, Docker, and node package manager (npm) configuration', under a heading for 'credentials and related files'. The entry turns Kubernetes, Docker and npm configuration into credentials. Write 'Kubernetes, Docker and npm configuration' (or 'configuration files').
  class: scope

### F14 Quantifier without source

#3 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim 4f776ab1be · "Search endpoint inventory for DEUTZ SerDia (DeutzUpdateTool.exe) and on every host found remove the campaign's scripts, executable and shortcuts ... and rotate browser-stored, cloud, Git and SSH credentials from a clean device"
  (low confidence) 'on every host found' applies credential rotation to every host that merely has the updater installed. Microsoft's guidance is 'Isolate devices with confirmed malicious execution', 'Review devices that received the payloads even if no execution was recorded' and 'Determine exposure before closing the incident'; the entry's own takeaway was narrowed to hosts that received the payloads. Scope the rotation step to hosts that received the payloads or to credentials a host with the updater had stored.
  class: scope

#4 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim feef784107 · "Microsoft's hardening step is App Control for Business or AppLocker restricting script and binary execution from user-writable locations such as the Startup folders"
  (low confidence) Microsoft's recommended-settings list carries several hardening steps (cloud-delivered protection, tamper protection, EDR in block mode, attack surface reduction rules for VBScript, App Control or AppLocker); 'the hardening step' presents one of them as the only one. Write 'One of Microsoft's hardening steps is ...' or name the ASR rules too.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (F14 2, F3 2, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "28a51351be"
  url_or_quote: "The updater pulls content from a non-vendor domain; Microsoft could not confirm which update script was compromised but names that update path as the likely one"
  summary: "The cited Microsoft page says only that the updater 'would periodically pull updates from a different domain' than the official deutz.com, and its IOC table says deutz-diagnose[.]de 'Also hosts the legitimate update service; domain-only matches need context'. No page calls it non-vendor (Field Effect, not cited on this clause, says it 'has not determined who operates it'). Reword to 'a different domain from the vendor's official site, which also hosts the legitimate update service'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "ac2ee95e2d"
  url_or_quote: "AWS, Git, vault, Kubernetes, Docker and npm credentials"
  summary: "(low confidence) Microsoft's list reads 'Amazon Web Services (AWS) and Git credentials, vault tokens, and Kubernetes, Docker, and node package manager (npm) configuration', under a heading for 'credentials and related files'. The entry turns Kubernetes, Docker and npm configuration into credentials. Write 'Kubernetes, Docker and npm configuration' (or 'configuration files')."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "4f776ab1be"
  url_or_quote: "Search endpoint inventory for DEUTZ SerDia (DeutzUpdateTool.exe) and on every host found remove the campaign's scripts, executable and shortcuts ... and rotate browser-stored, cloud, Git and SSH credentials from a clean device"
  summary: "(low confidence) 'on every host found' applies credential rotation to every host that merely has the updater installed. Microsoft's guidance is 'Isolate devices with confirmed malicious execution', 'Review devices that received the payloads even if no execution was recorded' and 'Determine exposure before closing the incident'; the entry's own takeaway was narrowed to hosts that received the payloads. Scope the rotation step to hosts that received the payloads or to credentials a host with the updater had stored."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "feef784107"
  url_or_quote: "Microsoft's hardening step is App Control for Business or AppLocker restricting script and binary execution from user-writable locations such as the Startup folders"
  summary: "(low confidence) Microsoft's recommended-settings list carries several hardening steps (cloud-delivered protection, tamper protection, EDR in block mode, attack surface reduction rules for VBScript, App Control or AppLocker); 'the hardening step' presents one of them as the only one. Write 'One of Microsoft's hardening steps is ...' or name the ASR rules too."
```

## Retro

The scope's passages for the PAN-OS and Etherscan claims were on target and let one grep per page settle most rows; the DEUTZ passages were pointers only and needed the Microsoft IOC table read for the domain claim.
A grep of the Microsoft page for 'legitimate|vendor|official' settled the non-vendor-domain claim; adding such an ownership term list to the ledger's absence mentions would save a call.
