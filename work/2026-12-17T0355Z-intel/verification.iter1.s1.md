**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T04:56:02Z · ended_at=2026-12-17T05:03:56Z · duration_seconds=474

## Verification report: 2026-12-17T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim ed18a4003e · "Cisco reports active exploitation since November 2026 of CVE-2026-131524"
  immediate_action turns Cisco's 'In November 2026, the Cisco Product Security Incident Response Team (PSIRT) became aware of active exploitation' (awareness date) into exploitation 'since November 2026'. The Hacker News, cited by the entry for the gaps in the advisory, says it 'does not say ... when the attacks began'. Write 'Cisco's PSIRT became aware of active exploitation in November 2026' (as the summary already does).
  class: date

#2 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim a85c16181b · "because Cisco reports exploitation since November 2026 and lists no workaround"
  Same defect as immediate_action: Cisco dates only when its PSIRT became aware (November 2026); the Hacker News says the advisory does not say when the attacks began. 'Exploitation since November 2026' states a start date no source gives. Reword to 'became aware of exploitation in November 2026'.
  class: date

#3 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim d32b3a38d9 · "Cisco's advisory of 2026-12-16 describes a heap-based buffer overflow from improper handling of an internal buffer in the VPN web server"
  The cited Cisco advisory (fresh read and raw page) says only 'This vulnerability is due to improper handling of an internal buffer'; the word heap appears nowhere on it, nor on the CVE record. 'Heap-based buffer overflow' is CISA's catalogue name and NCSC-CH's wording. Attribute 'heap-based' to those pages (or cite them for it) and keep the Cisco clause to the buffer-handling cause.
  class: date

#6 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim 80c2850665 · "ASA and FTD SSL VPN where a tunnel group does not use certificate authentication with SCEP enrollment disabled"
  (low confidence) The four companion cves[].affected fields state the negation of Cisco's exception, not its affirmative condition: Cisco says the flaws affect devices 'configured for remote SSL VPN and a tunnel group with an authentication method that requires interactive follow-up steps, such as LDAP, RADIUS, or LOCAL authentication' (The Hacker News repeats 'authenticates users interactively'), and carry no version boundary. Restate with the vendor's condition and the 'vulnerable release before the first fixed release' limit. Applies to the four rows 131525, 131527, 131526, 131529.
  class: scope

#7 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim 0c1c12a86e · "affected: ASA and FTD SSL VPN where a tunnel group does not use certificate authentication ...; vector: zero-click"
  (low confidence) Same affected-field wording as CVE-2026-131525 (see that finding). In addition vector 'zero-click' sits against Cisco's CVSS vector for this CVE, 'CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:N' (UI:R: it hijacks another user's in-progress login).
  class: scope

#8 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim 0e53afc477 · "affected: ASA and FTD SSL VPN where a tunnel group does not use certificate authentication with SCEP enrollment disabled"
  (low confidence) Same affected-field wording defect as CVE-2026-131525 (Cisco's affirmative condition is an interactive authentication method such as LDAP, RADIUS or LOCAL).
  class: scope

#9 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim 20acaf78f1 · "affected: ASA and FTD SSL VPN where a tunnel group does not use certificate authentication with SCEP enrollment disabled"
  (low confidence) Same affected-field wording defect as CVE-2026-131525 (Cisco's affirmative condition is an interactive authentication method such as LDAP, RADIUS or LOCAL).
  class: scope

#10 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim 9d5b1d8388 · "says the activity of 2026-12-15 targeted one of Defused Cyber's NetScaler decoys"
  Field Effect dates the report, not the activity: 'On December 15, 2026, researchers reported exploitation of CVE-2026-141110 ... The activity targeted one of the firm's NetScaler decoys.' The CSA note says the six-hour session 'ended before that report', so the activity ran earlier on an unpublished date. Write 'Defused Cyber's report of 2026-12-15 says the activity targeted ...'.
  class: date

#11 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim eb4cde7834 · "differed from the PoC in format and parameter names, so the attacker adapted the exploit"
  Field Effect hedges: 'The request captured by Defused Cyber differed from the published PoC in format and parameter names, suggesting the threat actor adapted the exploit rather than running it unchanged.' CSA likewise says 'which suggests'. 'So the attacker adapted the exploit' drops the hedge; write 'suggesting the attacker adapted the exploit'.
  class: modality

#12 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim b5c774e0f0 · "that Defused has not published its evidence and that no independent party has confirmed it"
  The CSA sentence is narrower: 'Defused has not published the evidence behind the AI attribution, and no independent party has confirmed it.' The entry widens it to all of Defused's evidence. (CSA's separate 'The account of exploitation comes from a single source' supports the no-independent-confirmation point.) Restore 'behind the AI attribution' in the first clause.
  class: scope

### F4 Unsupported / hallucinated facts

#15 · runs/2026-12-17/2026-12-17T0355Z-intel · "Single-source carve-outs: Drupal core (project security advisory), Dirty Wrap (the researcher's write-up, notable with no actions), the Redis entry (Redis's own statement with two outlets relaying it)."
  The Redis entry (entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md) carries verification: multi-source and its sourcing_note says 'StepSecurity reconstructs the workflow pushes from public GitHub records; Aikido's view that the workflows ran is its own assessment'. The two outlets are not described there as relaying Redis, and it is not filed as a single-source carve-out. Either the note or the entry's verification is wrong; correct the note to the decision actually taken.

### F8 Needs more research

#5 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · "upgrade ... to at least the first fixed release of Cisco's September 2026 hardening advisory"
  Every action, the Defender takeaway and the cves[] fixed fields point to 'the first fixed release' in tables the entry never states, while the cited SSL VPN advisory's 'Fixed Releases' table (and The Hacker News's 'What to Install') carries the builds: ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD hot fixes 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2 (Secure Firewall 200 Series) and 10.1.1-E-1 (other platforms); 'Migrate to a fixed release' for ASA 9.18 and earlier, 9.23 and FTD 7.2 and earlier, 7.7, 10.0. The September hardening builds the immediate action names do not fix the four companion flaws, so the reader is sent to a hop that is not the most complete one. Add the combined fixed builds and the migrate-only trains.

### F11 Editorial / less-is-more flags

#13 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim b4c0b8e862 · "neither Citrix's bulletin, CISA's KEV catalogue nor any independent party confirms exploitation"
  The 2026-12-17 section never mentions the bulletin (it says only that Citrix has not confirmed the PoC link), so the record summary states more than its section; the bulletin point sits in the older 2026-12-16 section. Also the two new sources are filed as role corroborating while the sourcing_note and the 2026-12-16 section say they restate Defused without independent evidence and 'No other source corroborates the activity'. Align the record with the section and set the roles to match.

#14 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · "entities: product:cisco-secure-firewall-adaptive-security-appliance-asa, product:cisco-secure-firewall-threat-defense-ftd"
  The run added registry keys product:cisco-secure-firewall-asa-software and product:cisco-secure-firewall-threat-defense-ftd-software (entities/registry.yaml diff, run record entities_added), but no entry uses them: this entry, correctly, binds the existing product:cisco-secure-firewall-adaptive-security-appliance-asa and ...-ftd keys (first seen 2026-08-12). The two new keys are unbound duplicates of the same products. Drop them or fold them in as aliases.

### F14 Quantifier without source

#4 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim 92fe11136c · "four further flaws ... each of which could let an unauthenticated, remote attacker bypass authentication or hijack a session or login"
  CVE-2026-131526 is, per Cisco, an attacker able 'to cancel the in-progress multifactor authentication or password challenge login of another user', a denial of service, not a bypass or hijack. 'Each of which' overreaches for that row, which the entry's own parenthetical calls 'login cancellation denial of service'. Say 'three could let ... bypass authentication or hijack a session or login and one could cancel another user's login'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 8, editorial: 1, advisory: 6)

Coverage: no missed angle found (the Cisco 2026-12-16 advance notice lists only the two ASA and FTD advisories; the NCSC-CH Security Hub has no other post in the 26-hour window; the KEV window's 22 rows are all accounted for in the run record)
Claims: 40 in scope, 40 with a verdict row (F14 1, F3 10, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "ed18a4003e"
  url_or_quote: "Cisco reports active exploitation since November 2026 of CVE-2026-131524"
  summary: "immediate_action turns Cisco's 'In November 2026, the Cisco Product Security Incident Response Team (PSIRT) became aware of active exploitation' (awareness date) into exploitation 'since November 2026'. The Hacker News, cited by the entry for the gaps in the advisory, says it 'does not say ... when the attacks began'. Write 'Cisco's PSIRT became aware of active exploitation in November 2026' (as the summary already does)."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "a85c16181b"
  url_or_quote: "because Cisco reports exploitation since November 2026 and lists no workaround"
  summary: "Same defect as immediate_action: Cisco dates only when its PSIRT became aware (November 2026); the Hacker News says the advisory does not say when the attacks began. 'Exploitation since November 2026' states a start date no source gives. Reword to 'became aware of exploitation in November 2026'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "d32b3a38d9"
  url_or_quote: "Cisco's advisory of 2026-12-16 describes a heap-based buffer overflow from improper handling of an internal buffer in the VPN web server"
  summary: "The cited Cisco advisory (fresh read and raw page) says only 'This vulnerability is due to improper handling of an internal buffer'; the word heap appears nowhere on it, nor on the CVE record. 'Heap-based buffer overflow' is CISA's catalogue name and NCSC-CH's wording. Attribute 'heap-based' to those pages (or cite them for it) and keep the Cisco clause to the buffer-handling cause."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "92fe11136c"
  url_or_quote: "four further flaws ... each of which could let an unauthenticated, remote attacker bypass authentication or hijack a session or login"
  summary: "CVE-2026-131526 is, per Cisco, an attacker able 'to cancel the in-progress multifactor authentication or password challenge login of another user', a denial of service, not a bypass or hijack. 'Each of which' overreaches for that row, which the entry's own parenthetical calls 'login cancellation denial of service'. Say 'three could let ... bypass authentication or hijack a session or login and one could cancel another user's login'."
- code: F8
  category: needs-more-research
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  url_or_quote: "upgrade ... to at least the first fixed release of Cisco's September 2026 hardening advisory"
  summary: "Every action, the Defender takeaway and the cves[] fixed fields point to 'the first fixed release' in tables the entry never states, while the cited SSL VPN advisory's 'Fixed Releases' table (and The Hacker News's 'What to Install') carries the builds: ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD hot fixes 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2 (Secure Firewall 200 Series) and 10.1.1-E-1 (other platforms); 'Migrate to a fixed release' for ASA 9.18 and earlier, 9.23 and FTD 7.2 and earlier, 7.7, 10.0. The September hardening builds the immediate action names do not fix the four companion flaws, so the reader is sent to a hop that is not the most complete one. Add the combined fixed builds and the migrate-only trains."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "80c2850665"
  url_or_quote: "ASA and FTD SSL VPN where a tunnel group does not use certificate authentication with SCEP enrollment disabled"
  summary: "(low confidence) The four companion cves[].affected fields state the negation of Cisco's exception, not its affirmative condition: Cisco says the flaws affect devices 'configured for remote SSL VPN and a tunnel group with an authentication method that requires interactive follow-up steps, such as LDAP, RADIUS, or LOCAL authentication' (The Hacker News repeats 'authenticates users interactively'), and carry no version boundary. Restate with the vendor's condition and the 'vulnerable release before the first fixed release' limit. Applies to the four rows 131525, 131527, 131526, 131529."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "0c1c12a86e"
  url_or_quote: "affected: ASA and FTD SSL VPN where a tunnel group does not use certificate authentication ...; vector: zero-click"
  summary: "(low confidence) Same affected-field wording as CVE-2026-131525 (see that finding). In addition vector 'zero-click' sits against Cisco's CVSS vector for this CVE, 'CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:N' (UI:R: it hijacks another user's in-progress login)."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "0e53afc477"
  url_or_quote: "affected: ASA and FTD SSL VPN where a tunnel group does not use certificate authentication with SCEP enrollment disabled"
  summary: "(low confidence) Same affected-field wording defect as CVE-2026-131525 (Cisco's affirmative condition is an interactive authentication method such as LDAP, RADIUS or LOCAL)."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "20acaf78f1"
  url_or_quote: "affected: ASA and FTD SSL VPN where a tunnel group does not use certificate authentication with SCEP enrollment disabled"
  summary: "(low confidence) Same affected-field wording defect as CVE-2026-131525 (Cisco's affirmative condition is an interactive authentication method such as LDAP, RADIUS or LOCAL)."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "9d5b1d8388"
  url_or_quote: "says the activity of 2026-12-15 targeted one of Defused Cyber's NetScaler decoys"
  summary: "Field Effect dates the report, not the activity: 'On December 15, 2026, researchers reported exploitation of CVE-2026-141110 ... The activity targeted one of the firm's NetScaler decoys.' The CSA note says the six-hour session 'ended before that report', so the activity ran earlier on an unpublished date. Write 'Defused Cyber's report of 2026-12-15 says the activity targeted ...'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "eb4cde7834"
  url_or_quote: "differed from the PoC in format and parameter names, so the attacker adapted the exploit"
  summary: "Field Effect hedges: 'The request captured by Defused Cyber differed from the published PoC in format and parameter names, suggesting the threat actor adapted the exploit rather than running it unchanged.' CSA likewise says 'which suggests'. 'So the attacker adapted the exploit' drops the hedge; write 'suggesting the attacker adapted the exploit'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "b5c774e0f0"
  url_or_quote: "that Defused has not published its evidence and that no independent party has confirmed it"
  summary: "The CSA sentence is narrower: 'Defused has not published the evidence behind the AI attribution, and no independent party has confirmed it.' The entry widens it to all of Defused's evidence. (CSA's separate 'The account of exploitation comes from a single source' supports the no-independent-confirmation point.) Restore 'behind the AI attribution' in the first clause."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "b4c0b8e862"
  url_or_quote: "neither Citrix's bulletin, CISA's KEV catalogue nor any independent party confirms exploitation"
  summary: "The 2026-12-17 section never mentions the bulletin (it says only that Citrix has not confirmed the PoC link), so the record summary states more than its section; the bulletin point sits in the older 2026-12-16 section. Also the two new sources are filed as role corroborating while the sourcing_note and the 2026-12-16 section say they restate Defused without independent evidence and 'No other source corroborates the activity'. Align the record with the section and set the roles to match."
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  url_or_quote: "entities: product:cisco-secure-firewall-adaptive-security-appliance-asa, product:cisco-secure-firewall-threat-defense-ftd"
  summary: "The run added registry keys product:cisco-secure-firewall-asa-software and product:cisco-secure-firewall-threat-defense-ftd-software (entities/registry.yaml diff, run record entities_added), but no entry uses them: this entry, correctly, binds the existing product:cisco-secure-firewall-adaptive-security-appliance-asa and ...-ftd keys (first seen 2026-08-12). The two new keys are unbound duplicates of the same products. Drop them or fold them in as aliases."
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-17/2026-12-17T0355Z-intel
  url_or_quote: "Single-source carve-outs: Drupal core (project security advisory), Dirty Wrap (the researcher's write-up, notable with no actions), the Redis entry (Redis's own statement with two outlets relaying it)."
  summary: "The Redis entry (entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md) carries verification: multi-source and its sourcing_note says 'StepSecurity reconstructs the workflow pushes from public GitHub records; Aikido's view that the workflows ran is its own assessment'. The two outlets are not described there as relaying Redis, and it is not filed as a single-source carve-out. Either the note or the entry's verification is wrong; correct the note to the decision actually taken."
```

## Retro

The Cisco advisory extract drops the Details block (CVE id, CWE, heap wording), so a clause citing it for 'heap-based' needed a raw-page and CVE-record check; a scope passage flagging 'word absent from the cited page' would save the extra reads.
Run-record whole-run checks needed git diffs of the registry and cves_seen that the brief does not pre-compute; a short registry and cves_seen delta in the brief would cut about six calls.
