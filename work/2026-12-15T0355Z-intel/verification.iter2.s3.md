**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:02:01Z · ended_at=2026-12-15T05:07:07Z · duration_seconds=306

## Verification report: 2026-12-15T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- 8 (HashiCorp Exposure as-of wording): confirmed fixed; Exposure names the 2026-12-14 19:31 UTC bulletin update as the last state, and a fresh read on 2026-12-15 shows no later bulletin entry.
- 10 (DEUTZ Exposure workstations wording): confirmed fixed; matches Microsoft's 'diagnostic and other specialized-software workstations'.
- 11 and 12 (DEUTZ 'fully or partially automate'; incrementing not directly confirmed): confirmed fixed in body, summary and headline against the Microsoft passages. A residual modality point on the sourcing_note is raised as a new low-confidence F3.
- 13 (DEUTZ Startup sentence split from the Group Policy script): confirmed fixed; matches Microsoft's Startup-folder paragraph and the zz9911gpo.vbs placement line.
- 14 (DEUTZ actions[0] campaign's scripts, executable and shortcuts): confirmed fixed.
- 27 (Booba summary 'has also hit'): confirmed fixed; the Inside IT lede states the school attack as Booba's, so the plain wording holds.

### F3 Citation does not support the claim

#1 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim f6bdc90f78 · "Field Effect, which first detected the stealer on 2026-12-03, adds stored Wi-Fi keys and SSH keys to the list and saw the update tool uploading more data than it downloads"
  Microsoft's own list on the cited primary already carries SSH ('SSH: Private keys and configuration', and T1552.004 'SSH private keys'), so Field Effect does not add SSH keys; only stored Wi-Fi keys are Field Effect's addition (the entry's preceding Microsoft list simply omits SSH). Also Field Effect hedges the upload observation: 'It is unknown if this is an expected behavior' and 'has not determined what data DeutzUpdateTool.exe is uploading, where it is sent, or whether the uploads are related to the malware'; the sentence drops that hedge beside a stealer description. Fix: 'adds stored Wi-Fi keys', and say Field Effect has not tied the upload imbalance to the malware.
  class: attribution

#2 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim ed02da910d · "the agentic-framework link is Microsoft's lower-confidence assessment from naming and revision patterns"
  (low confidence) Microsoft: 'we assess that this supply-chain attack was conducted using an AOF, potentially ARTEX-derived, though we have lower confidence in attributing the activity to a specific framework.' The lower confidence attaches to naming a specific framework (ARTEX), not to the use of an agentic framework, which Microsoft says its investigation 'found'. The sourcing_note reads as if the agentic-framework use itself is low-confidence, and the headline and summary state the framework use without that hedge. Say the lower confidence is in attributing a specific framework.
  class: modality

#4 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 58445e3402 · "Unit 42 tracks Booba as CL-CRI-1316, sees no ransomware-as-a-service programme"
  (low confidence) Unit 42: 'This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time.' The record summary drops the hedge ('sees no'), while the entry's own summary and section keep 'does not appear to run'. Restore 'does not appear to run'.
  class: modality

### F9 Surface contradiction

#5 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "no public investigation has reconstructed how Booba gets in, and no victim confirms a route"
  (low confidence) The main analysis still says no public investigation has reconstructed Booba's entry, but the new Unit 42 section the entry now cites says 'incident responders have identified the following patterns: Initial access and lateral movement typically rely on compromised credentials (obtained from infostealer logs), exposed Remote Desktop Protocol (RDP) instances or compromised VPN access.' The Detection line was updated to Unit 42 but this analysis sentence was not; reconcile it (for example, no victim-specific reconstruction, while Unit 42 reports typical routes).

### F11 Editorial / less-is-more flags

#6 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 785c5aa5f8 · "which is earlier than the leak-site date the earlier update carried"
  The section refers to the entry's own earlier changelog section ('the earlier update carried'), which is edit narration rather than a neutral current fact. State the date instead (the 2026-12-11 Nau.ch report had ransomware.live dating the attack to Wednesday 2026-12-09).

#7 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "the Swiss school and French utility cases rest on the victims' own statements"
  (low confidence) For the school, the victim's statement as Inside IT quotes it confirms the attack and a ransom demand but does not name the group; the Booba link rests on 'Zum Angriff hat sich die Ransomware-Bande Booba Project alias Booba Team bekannt' (the group's claim) and, in Nau.ch, ransomware.live's listing. The earlier wording named ransomware.live's attribution; the new one drops it. Also the clause 'which differ ... and on Unit 42's own assessment' reads as if Proven Data and The Record differ on Unit 42's assessment.

### F14 Quantifier without source

#3 · 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential · claim 8a5ffbab7b · "treat every host that ran it since 2026-12-02 as exposed"
  (low confidence) Microsoft's guidance is 'Isolate devices with confirmed malicious execution', 'Review devices that received the payloads even if no execution was recorded' and 'Determine exposure before closing the incident'; it never says every host that ran the updater is exposed, and it counts 'over a thousand devices' without stating the population that runs the updater. Narrow to hosts that received the payloads or show the persistence artifacts, or present it as the entry's precaution rather than Microsoft's guidance.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 6)

Coverage: no missed angle found
Claims: 33 in scope, 33 with a verdict row (F14 1, F3 3, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "f6bdc90f78"
  url_or_quote: "Field Effect, which first detected the stealer on 2026-12-03, adds stored Wi-Fi keys and SSH keys to the list and saw the update tool uploading more data than it downloads"
  summary: "Microsoft's own list on the cited primary already carries SSH ('SSH: Private keys and configuration', and T1552.004 'SSH private keys'), so Field Effect does not add SSH keys; only stored Wi-Fi keys are Field Effect's addition (the entry's preceding Microsoft list simply omits SSH). Also Field Effect hedges the upload observation: 'It is unknown if this is an expected behavior' and 'has not determined what data DeutzUpdateTool.exe is uploading, where it is sent, or whether the uploads are related to the malware'; the sentence drops that hedge beside a stealer description. Fix: 'adds stored Wi-Fi keys', and say Field Effect has not tied the upload imbalance to the malware."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "ed02da910d"
  url_or_quote: "the agentic-framework link is Microsoft's lower-confidence assessment from naming and revision patterns"
  summary: "(low confidence) Microsoft: 'we assess that this supply-chain attack was conducted using an AOF, potentially ARTEX-derived, though we have lower confidence in attributing the activity to a specific framework.' The lower confidence attaches to naming a specific framework (ARTEX), not to the use of an agentic framework, which Microsoft says its investigation 'found'. The sourcing_note reads as if the agentic-framework use itself is low-confidence, and the headline and summary state the framework use without that hedge. Say the lower confidence is in attributing a specific framework."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential
  claim_id: "8a5ffbab7b"
  url_or_quote: "treat every host that ran it since 2026-12-02 as exposed"
  summary: "(low confidence) Microsoft's guidance is 'Isolate devices with confirmed malicious execution', 'Review devices that received the payloads even if no execution was recorded' and 'Determine exposure before closing the incident'; it never says every host that ran the updater is exposed, and it counts 'over a thousand devices' without stating the population that runs the updater. Narrow to hosts that received the payloads or show the persistence artifacts, or present it as the entry's precaution rather than Microsoft's guidance."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: "58445e3402"
  url_or_quote: "Unit 42 tracks Booba as CL-CRI-1316, sees no ransomware-as-a-service programme"
  summary: "(low confidence) Unit 42: 'This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time.' The record summary drops the hedge ('sees no'), while the entry's own summary and section keep 'does not appear to run'. Restore 'does not appear to run'."
- code: F9
  category: surface-contradiction
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  url_or_quote: "no public investigation has reconstructed how Booba gets in, and no victim confirms a route"
  summary: "(low confidence) The main analysis still says no public investigation has reconstructed Booba's entry, but the new Unit 42 section the entry now cites says 'incident responders have identified the following patterns: Initial access and lateral movement typically rely on compromised credentials (obtained from infostealer logs), exposed Remote Desktop Protocol (RDP) instances or compromised VPN access.' The Detection line was updated to Unit 42 but this analysis sentence was not; reconcile it (for example, no victim-specific reconstruction, while Unit 42 reports typical routes)."
- code: F11
  category: editorial-advisory
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: "785c5aa5f8"
  url_or_quote: "which is earlier than the leak-site date the earlier update carried"
  summary: "The section refers to the entry's own earlier changelog section ('the earlier update carried'), which is edit narration rather than a neutral current fact. State the date instead (the 2026-12-11 Nau.ch report had ransomware.live dating the attack to Wednesday 2026-12-09)."
- code: F11
  category: editorial-advisory
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  url_or_quote: "the Swiss school and French utility cases rest on the victims' own statements"
  summary: "(low confidence) For the school, the victim's statement as Inside IT quotes it confirms the attack and a ransom demand but does not name the group; the Booba link rests on 'Zum Angriff hat sich die Ransomware-Bande Booba Project alias Booba Team bekannt' (the group's claim) and, in Nau.ch, ransomware.live's listing. The earlier wording named ransomware.live's attribution; the new one drops it. Also the clause 'which differ ... and on Unit 42's own assessment' reads as if Proven Data and The Record differ on Unit 42's assessment."
```

## Retro

The Inside IT extract is paywalled and the school statement sits only in the raw HTML articleBody JSON; grepping the raw page with grep -o found it, but the ledger's mentions rows (restore/demand/ransom x0) pointed at the extract and would mislead.
A scope row for a paywalled page could carry a hint to grep the other copy first.
