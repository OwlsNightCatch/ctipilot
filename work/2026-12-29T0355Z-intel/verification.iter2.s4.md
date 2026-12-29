**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:37Z · ended_at=2026-12-29T05:38:56Z · duration_seconds=199

## Verification report: 2026-12-29T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 53 (unit-42, PowerShell/cmd child of the client in Detection): confirmed fixed, matches 'LOLBin children' and 'Defense tampering'.
- 54 (unit-42, Digger steals credentials): fixed in the entry; the registry summaries for malware:digger and actor:cl-cri-1313 still omit it (finding #2).
- 55 (unit-42, IIS upload portal and T1190): confirmed fixed against the page (one wording slip, F11).
- 56 (unit-42, references[] to the May Microsoft entry): confirmed, the referenced entry exists.
- 63 (SOGo, 5.12.14 does not close the file-read flaw): confirmed, matches mailcow 'there is still no SOGo release with it'; the linked entry exists.
- 64 (SOGo detection sign): confirmed, follows from 'inject SQL through an unescaped session key'.
- 94 (Berikon body one paragraph closing on the notice): confirmed.
- 95 (Berikon shortened to two sentences and a takeaway): confirmed, facts match the 2026-12-27 notice.

### F8 Needs more research

#1 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · claim 3df15a8045 · "They then deleted the web shells while the service kept running"
  The attacker's AnyDesk uninstall command is missing, so the sentence makes no sense and a responder who sees it may take AnyDesk as removed. Unit 42: 'the attackers ran AnyDesk's uninstall command (--remove) and deleted their web shells. The AnyDesk service, however, kept running and stayed connected to AnyDesk relays'. Fix: 'They then ran AnyDesk's uninstall command (--remove) and deleted the web shells, yet the service kept running' (a Detection bullet for '--remove' with the service still running is the sign, if one is wanted).
  class: actions

#2 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · claim ccd0339400, 4d17dd17f7 · "Remote access trojan and cryptocurrency miner manager delivered through a rogue ScreenConnect client"
  The iteration 1 fix added credential theft to the entry only. entities/registry.yaml still describes Digger as 'Remote access trojan and cryptocurrency miner manager' (malware:digger) and 'the Digger RAT and miner manager' (actor:cl-cri-1313). Unit 42: 'Digger combines credential theft, remote access and miner management, so we treat it as a stealer with RAT capabilities', so an entity-page reader would not rotate credentials. Fix: add 'credential stealer' to both registry summaries.

### F11 Editorial / less-is-more flags

#3 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · claim b76ac1d422 · ""techniques": ["T1190", "T1219", "T1036", "T1053.005", "T1547.001", "T1685", "T1505.003", "T1105"]"
  Two behaviours the body and page state have no id: the operator-pushed PowerShell script (T1059.001) and AnyDesk installed as a service (T1543.003); Unit 42 says the attackers 'installed it silently as a service'. Fix: add both to techniques[].

#4 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · claim 9aaf2f0cdd · "whose upload form did not validate file types and ran them as SYSTEM"
  'ran them' reads as running the file types. The page: 'It accepted server-side script files and ran them with SYSTEM privileges'. Fix: 'whose upload form did not validate file types and ran uploaded scripts as SYSTEM'.

#5 · 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed · claim dd17749c18, f3e018ded3 · "The Berikon (Aargau) electricity utility says a targeted attack"
  Both cited notices are the commune's ('Am 23. Dezember 2026 hat die Gemeinde über den Cyberangriff ... informiert'), as the sourcing note says, but the summary has the utility saying it and the registry record attributes '(EW Berikon, December 2026)'. The utility belongs to the commune, so nothing is misled. Fix: 'The commune of Berikon (Aargau) says ...' and '(Gemeinde Berikon, December 2026)'.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 3)

Coverage: no missed angle found
Claims: 43 in scope, 43 with a verdict row (ok 43)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  claim_id: "3df15a8045"
  url_or_quote: "They then deleted the web shells while the service kept running"
  summary: "The attacker's AnyDesk uninstall command is missing, so the sentence makes no sense and a responder who sees it may take AnyDesk as removed. Unit 42: 'the attackers ran AnyDesk's uninstall command (--remove) and deleted their web shells. The AnyDesk service, however, kept running and stayed connected to AnyDesk relays'. Fix: 'They then ran AnyDesk's uninstall command (--remove) and deleted the web shells, yet the service kept running' (a Detection bullet for '--remove' with the service still running is the sign, if one is wanted)."
- code: F8
  category: needs-more-research
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  claim_id: "ccd0339400, 4d17dd17f7"
  url_or_quote: "Remote access trojan and cryptocurrency miner manager delivered through a rogue ScreenConnect client"
  summary: "The iteration 1 fix added credential theft to the entry only. entities/registry.yaml still describes Digger as 'Remote access trojan and cryptocurrency miner manager' (malware:digger) and 'the Digger RAT and miner manager' (actor:cl-cri-1313). Unit 42: 'Digger combines credential theft, remote access and miner management, so we treat it as a stealer with RAT capabilities', so an entity-page reader would not rotate credentials. Fix: add 'credential stealer' to both registry summaries."
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  claim_id: "b76ac1d422"
  url_or_quote: '"techniques": ["T1190", "T1219", "T1036", "T1053.005", "T1547.001", "T1685", "T1505.003", "T1105"]'
  summary: "Two behaviours the body and page state have no id: the operator-pushed PowerShell script (T1059.001) and AnyDesk installed as a service (T1543.003); Unit 42 says the attackers 'installed it silently as a service'. Fix: add both to techniques[]."
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  claim_id: "9aaf2f0cdd"
  url_or_quote: "whose upload form did not validate file types and ran them as SYSTEM"
  summary: "'ran them' reads as running the file types. The page: 'It accepted server-side script files and ran them with SYSTEM privileges'. Fix: 'whose upload form did not validate file types and ran uploaded scripts as SYSTEM'."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed
  claim_id: "dd17749c18, f3e018ded3"
  url_or_quote: "The Berikon (Aargau) electricity utility says a targeted attack"
  summary: "Both cited notices are the commune's ('Am 23. Dezember 2026 hat die Gemeinde über den Cyberangriff ... informiert'), as the sourcing note says, but the summary has the utility saying it and the registry record attributes '(EW Berikon, December 2026)'. The utility belongs to the commune, so nothing is misled. Fix: 'The commune of Berikon (Aargau) says ...' and '(Gemeinde Berikon, December 2026)'."
```

## Retro

The scope's passages for the Unit 42 rows were cut at ~400 characters, so the page sections had to be re-read by line range; no other friction.
