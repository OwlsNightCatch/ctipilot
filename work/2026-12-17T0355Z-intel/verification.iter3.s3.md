**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:33:10Z · ended_at=2026-12-17T05:37:47Z · duration_seconds=277

## Verification report: 2026-12-17T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- 9 (FortiWeb section scope): confirmed fixed in the section, which now reads 'every FortiWeb on an affected build whose GUI is reachable' (Fortinet table lists only 8.0.2-8.0.5, 7.6.5-7.6.9, 7.4.10-7.4.13, 7.2.12); the same unqualified 'every FortiWeb whose GUI was reachable' still stands in immediate_action (low-confidence F14).
- 15 (CODESYS record summary): partly fixed, the Zeek out-of-order-block alert is now named and matches the detect page ('8 or more earlier blocks of its channel were missing'); the command ID 0xFFFF request in the section is still not named (low-confidence F11).

### F3 Citation does not support the claim

#1 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim e9048ef1f6 · "Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships, and two public proof-of-concept repositories now exist; Limes's honeypots logged the first exploit attempt on 2026-12-16, with nothing following ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/changelog/))"
  (low confidence) The clause now ends on the Limes changelog, which carries 'fixed versions for Windows-based runtimes (3.5.22.50)', 'The fix for Linux-based runtimes (4.24.0.0) is planned for December 2026', 'Two public proofs of concept for CVE-2026-127148 are on GitHub' and the 16 December honeypot item, but not the 'RTE', 'ARM and PLC-vendor' grouping or 'that restriction is the only lever' (those rest on CERT@VDE VDE-2026-169, cited one sentence earlier, and the Ostorlab cite that used to end this clause now follows only the next clause). Fix: re-cite the version and mitigation part to VDE-2026-169 or end that part with its own citation.
  class: scope

### F11 Editorial / less-is-more flags

#3 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim dd1231d7a4 · "its detection guide of 2026-12-16 adds the network signal for the online-protocol flaw (data blocks sent far out of order before any login, also on encrypted sessions), the default CODESYS ports to watch, signs of a break-in, the file and package versions that mark a fixed runtime and a Zeek analyser's out-of-order-block alert."
  (low confidence) The delta-15 remediation added the Zeek analyser alert, but the section still also states 'the public exploits also send a service request with command ID 0xFFFF' (detect page: 'The public exploits also send a service request with command ID 0xFFFF.'), which the record summary does not name. Advisory only: add it to the signal clause or accept the omission.

### F14 Quantifier without source

#2 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 062b6c167b · "then review administrator accounts and recent configuration changes on every FortiWeb whose GUI was reachable, because an account created before patching survives the upgrade"
  (low confidence) The iteration-2 finding on the 2026-12-17 section ('every FortiWeb whose GUI is reachable' reaches builds the advisory does not list) was fixed there, but immediate_action keeps the same widening. Censys (https://censys.com/advisory/cve-2026-142383/) limits the review to 'If a management GUI was reachable while the appliance ran an affected build', and the Fortinet table lists only 8.0.2-8.0.5, 7.6.5-7.6.9, 7.4.10-7.4.13 and 7.2.12 (Censys: 'The 7.0 branch is not listed as affected'). The preceding clause names the builds, so the reading may be 'of those'; narrowing to 'every FortiWeb that ran an affected build with its GUI reachable', as actions[1] already does, removes the doubt. The title 'Upgrade FortiWeb with a reachable GUI today' carries the same unqualified scope.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (F14 1, F3 1, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: "e9048ef1f6"
  url_or_quote: "Update the Windows and RTE products to 3.5.22.50 now; for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships, and two public proof-of-concept repositories now exist; Limes's honeypots logged the first exploit attempt on 2026-12-16, with nothing following ([Limes Security, 2026-12-16](https://plc2shell.com/en/plc2shell-vulnerability/changelog/))"
  summary: "(low confidence) The clause now ends on the Limes changelog, which carries 'fixed versions for Windows-based runtimes (3.5.22.50)', 'The fix for Linux-based runtimes (4.24.0.0) is planned for December 2026', 'Two public proofs of concept for CVE-2026-127148 are on GitHub' and the 16 December honeypot item, but not the 'RTE', 'ARM and PLC-vendor' grouping or 'that restriction is the only lever' (those rest on CERT@VDE VDE-2026-169, cited one sentence earlier, and the Ostorlab cite that used to end this clause now follows only the next clause). Fix: re-cite the version and mitigation part to VDE-2026-169 or end that part with its own citation."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: "062b6c167b"
  url_or_quote: "then review administrator accounts and recent configuration changes on every FortiWeb whose GUI was reachable, because an account created before patching survives the upgrade"
  summary: "(low confidence) The iteration-2 finding on the 2026-12-17 section ('every FortiWeb whose GUI is reachable' reaches builds the advisory does not list) was fixed there, but immediate_action keeps the same widening. Censys (https://censys.com/advisory/cve-2026-142383/) limits the review to 'If a management GUI was reachable while the appliance ran an affected build', and the Fortinet table lists only 8.0.2-8.0.5, 7.6.5-7.6.9, 7.4.10-7.4.13 and 7.2.12 (Censys: 'The 7.0 branch is not listed as affected'). The preceding clause names the builds, so the reading may be 'of those'; narrowing to 'every FortiWeb that ran an affected build with its GUI reachable', as actions[1] already does, removes the doubt. The title 'Upgrade FortiWeb with a reachable GUI today' carries the same unqualified scope."
- code: F11
  category: editorial-advisory
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: "dd1231d7a4"
  url_or_quote: "its detection guide of 2026-12-16 adds the network signal for the online-protocol flaw (data blocks sent far out of order before any login, also on encrypted sessions), the default CODESYS ports to watch, signs of a break-in, the file and package versions that mark a fixed runtime and a Zeek analyser's out-of-order-block alert."
  summary: "(low confidence) The delta-15 remediation added the Zeek analyser alert, but the section still also states 'the public exploits also send a service request with command ID 0xFFFF' (detect page: 'The public exploits also send a service request with command ID 0xFFFF.'), which the record summary does not name. Advisory only: add it to the signal clause or accept the omission."
```

## Retro

The Fortinet PSIRT cache and a fresh read agreed, so the fresh read of a living page cost one call and settled the disputed Known Exploited field.
The scope carried no rating row for the CODESYS entry, so its priority (notable) was not re-judged after the honeypot exploit attempt; adding a rating row on entries whose exploitation state changed would make that checkable.
