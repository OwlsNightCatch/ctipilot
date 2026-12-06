**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T04:30:32Z · ended_at=2026-12-06T04:37:44Z · duration_seconds=432

## Verification report: 2026-12-06T0355Z-intel (iter2, role post-fix)

### Deltas

- 1. F3 GL.iNet summary 'root reverse shells': confirmed fixed. Summary now reads 'the reverse-shell and other connections to a destination it lists', matching the GL.iNet timeline ('outbound investigation connections, including reverse-shell connections'); no 'root' attributed to GL.iNet.
- 2. F3 GL.iNet record summary: confirmed fixed, same wording; record summary matches the section.
- 3. F3 BleepingComputer clause: confirmed fixed. Section says 'BleepingComputer reports that RemoteToHome claims GL.iNet used the same AstroWarp/SD-WAN command injection', which the BC page carries; the 2026-12-05 review date now sits in the sentence cited to the RemoteToHome page ('Last reviewed: 2026-12-05 23:26 UTC').
- 4. F9 main-analysis root-reverse-shell clause: confirmed fixed. The clause is gone from paragraph 2; the Detection line points to Triage; Triage, summary, record summary and section agree on GL.iNet's word versus RemoteToHome's assessment; no remaining paragraph frames the 2026-11-20/21 shells as attacker activity. Residual: new F3 on the Detection line's state-file date boundary (4a0a950790), a pre-existing clause.
- 5. F4 run record censys-advisories orphan key: confirmed fixed. PyYAML parses every sources_changed item as exactly {id, change}; the censys row carries only its own note, and the Revision watch paragraph states the Acronis page matches.
- 6. F11 'that message field': confirmed fixed. The section now names 'the address field of a GoodCloud virtual_ip_info message', as the RemoteToHome page does.
- 7. F7 Infomaniak length (low confidence): second section paragraph removed, DPO Partage point stays in Exposure; entry still exceeds the two-sentence routine floor, re-raised as advisory (low confidence).
- 8. F11 'The entry' wording: confirmed fixed, reads 'Infomaniak's status entry names no ...'.

### F3 Citation does not support the claim

#1 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · claim 4a0a950790 · "RemoteToHome lists outbound `nc` sessions running an interactive shell (see Triage) and, surviving a restart, an empty state file in /etc dated 2026-11-20 or later on a router that does not use AstroWarp"
  The cited RemoteToHome page (https://github.com/RemoteToHome-io/gl-security-incident-2026) gives the state-file boundary as '20 November 2026 or later' in its signs table and then widens it in the same row: 'The first calls we know of were on 19 November, so a file dated 19 November counts too' (its check-a-device row says the same, 'Added 27 November 2026: a file dated 19 November counts too'). The Detection line states the narrower 2026-11-20 boundary, so a hunter would skip a file dated 2026-11-19. Fix: say 'dated 2026-11-19 or later' and keep the citation.
  class: date

#2 · 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · claim 807f13c035 · "BleepingComputer found that the installer script replaces the netstat utility with a script that hides the attacker's server from connection listings"
  (low confidence) BleepingComputer (https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/) writes 'replacing the legitimate netstat utility with a modified shell script that filters out connections to `66.245.219[.]252`, potentially hiding the malware's communications from administrators examining network connections'. The entry states the effect as fact ('hides') and drops the page's 'potentially'. The filtering itself is carried, so the fix is small: 'filters connections to the attacker's server out of its output, potentially hiding them from administrators'.
  class: modality

### F7 Drop

#3 · 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily · "priority: routine ... Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 ..."
  (low confidence) The entry is routine with no vector, no actor and no behaviour beyond the impact (the entry's own summary says so), which the incident floor caps at two sentences, yet it carries a three-sentence opening paragraph, a three-sentence Exposure line, a Defender takeaway and a two-sentence update section; the update section's first sentence restates the second sentence of the opening paragraph (0.2 %, key replacement, fixed flaw, customers without the e-mail not concerned). The Swiss Exposure and takeaway lines are actionable, so this is advisory: if trimmed, cut the duplicated update-section sentence or the opening paragraph's restatement first.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 2)

Coverage: no missed angle found at the critical/high bar (KEV window 0 additions; Veeam SPC exploitation is covered by the 2026-08-06 entry, OpenEMR/VulnCheck was dropped on 2026-12-05). Below the bar, not flagged: Mixpanel's new intrusion (BleepingComputer 2026-12-05, via a flaw in an external open-source component, OAuth access revoked, project API secret auth disabled) sits in news-seen with no disposition in the run record; no Swiss or public-sector nexus and customer scope undisclosed.
Claims: 23 in scope, 23 with a verdict row (F3 2, ok 21)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  claim_id: 4a0a950790
  url_or_quote: "RemoteToHome lists outbound `nc` sessions running an interactive shell (see Triage) and, surviving a restart, an empty state file in /etc dated 2026-11-20 or later on a router that does not use AstroWarp"
  summary: "The cited RemoteToHome page (https://github.com/RemoteToHome-io/gl-security-incident-2026) gives the state-file boundary as '20 November 2026 or later' in its signs table and then widens it in the same row: 'The first calls we know of were on 19 November, so a file dated 19 November counts too' (its check-a-device row says the same, 'Added 27 November 2026: a file dated 19 November counts too'). The Detection line states the narrower 2026-11-20 boundary, so a hunter would skip a file dated 2026-11-19. Fix: say 'dated 2026-11-19 or later' and keep the citation."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix
  claim_id: 807f13c035
  url_or_quote: "BleepingComputer found that the installer script replaces the netstat utility with a script that hides the attacker's server from connection listings"
  summary: "(low confidence) BleepingComputer (https://www.bleepingcomputer.com/news/security/hackers-exploit-glinet-cloud-flaw-to-infect-routers-kvm-devices/) writes 'replacing the legitimate netstat utility with a modified shell script that filters out connections to `66.245.219[.]252`, potentially hiding the malware's communications from administrators examining network connections'. The entry states the effect as fact ('hides') and drops the page's 'potentially'. The filtering itself is carried, so the fix is small: 'filters connections to the attacker's server out of its output, potentially hiding them from administrators'."
- code: F7
  category: drop
  entry: 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily
  url_or_quote: "priority: routine ... Infomaniak Network SA, a hosting provider in Geneva, told its customers by e-mail on 2026-12-04 ..."
  summary: "(low confidence) The entry is routine with no vector, no actor and no behaviour beyond the impact (the entry's own summary says so), which the incident floor caps at two sentences, yet it carries a three-sentence opening paragraph, a three-sentence Exposure line, a Defender takeaway and a two-sentence update section; the update section's first sentence restates the second sentence of the opening paragraph (0.2 %, key replacement, fixed flaw, customers without the e-mail not concerned). The Swiss Exposure and takeaway lines are actionable, so this is advisory: if trimmed, cut the duplicated update-section sentence or the opening paragraph's restatement first."
```

## Retro

The scope's passages for the Infomaniak status page were the Fuites Infos extract, not the status page; the status page body had to be read separately (small page, cheap).
A living GitHub page (RemoteToHome, 134 kB) carries later 'Added/Updated' notes in separate tables; grepping the claim's own topic across the whole page (state file) found a boundary the pre-located passage did not show. A scope hint listing 'other rows on the page naming the same term' would make this routine.
none further
