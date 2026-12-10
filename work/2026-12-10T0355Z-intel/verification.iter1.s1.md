**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:10:42Z · ended_at=2026-12-10T05:19:03Z · duration_seconds=501

## Verification report: 2026-12-10T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#4 · 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now · claim 4d1a5a7d7b · "CrowdStrike reports three compromises of Apereo CAS single sign-on servers in October 2026 through an unauthenticated remote code execution flaw that Apereo fixed in 7.3.8.3 on 2026-09-08 and that has no CVE"
  CrowdStrike: 'While the initial exploit vector was not directly observed' and 'The likely initial vector was an unauthenticated Spring Expression Language (SpEL) injection vulnerability in Apereo CAS with no assigned CVE'; the tie to Apereo's 2026-09-08 flaw is 'closely match' / 'strongly suggests'. The immediate_action (the field readers act on) states the Apereo-fixed flaw as the established vector; the body and sourcing_note keep it as likely. Carry 'likely' into the sentence.
  class: modality

#7 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · claim fbb66f233a · "so an organization whose staff hold guest accounts in Nestlé's tenant has its people in the leaked samples"
  BleepingComputer says only that the samples 'include both internal Nestlé employee accounts and external guest accounts'. It does not say every guest account is in the samples (a 218.4 KB sample and a 62 MB archive against a claimed 987,400 records), and the entry's own takeaway tells the reader to ask the Nestlé contact 'whether those accounts were in the affected directory'. Say the guest accounts of such an organization may be among the records the groups claim.
  class: modality

#9 · 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily · claim 6768437c46 · "Infomaniak: backups of a few hundred customer accounts downloaded; encryption key reached, data treated as exposed"
  (low confidence) Infomaniak's status page says the download covered 'une partie des copies de sauvegarde' and that 'quelques centaines de comptes clients' were concerned; Fuites Infos reports the e-mail says the copies were 'potentiellement' downloaded. The headline reads as every backup of those accounts downloaded. 'a download of backups concerning a few hundred customer accounts' keeps the source's scope.
  class: modality

#10 · 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now · claim 35e2802755 · "CrowdStrike recommends updating to release 7.3.8.3 or later, egress allowlists for CAS instances, monitoring for anomalous child processes of the Java CAS process, and minimal containers with interpreters such as JShell and Python restricted where not required"
  (low confidence) The CrowdStrike recommendation list reads 'Consider deploying CAS instances in minimal containers with only the runtime dependencies required for operation, and disable or restrict interpreters such as JShell and Python where not operationally required'. The hedge 'Consider' is dropped for that one item.
  class: modality

### F4 Unsupported / hallucinated facts

#8 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · "entities/registry.yaml actor:emperador summary: 'Data-extortion group that listed Nestlé on 2026-12-06 with an $80 million demand and, per BleepingComputer, an earlier victim Holcim in early November'"
  The cited BleepingComputer page has no mention of Holcim (0 hits in both cached bodies). The Holcim claim (Emperador attacked Holcim in early November, per Inside IT) is on the watson.ch article the run read (https://www.watson.ch/wirtschaft/schweiz/806686628-80-millionen-dollar-gefordert-nestle-untersucht-moeglichen-cyberangriff). Re-attribute the clause to watson.ch/Inside IT or drop it from the registry summary.
  class: attribution

#11 · 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador · claim eefaa110e6 · "techniques: [T1087.004]"
  (low confidence) T1087.004 is Cloud Account Discovery. BleepingComputer and Dow Jones state no attacker behavior: only that the groups claim Entra ID directory records and that BleepingComputer found matching user records. How the directory was obtained (enumeration, common third party, independent breach) is explicitly unknown ('it is unclear whether ... obtained the data from a common third party'). The id is an inference from the data type, not a described behavior.
  class: attribution

### F11 Editorial / less-is-more flags

#12 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended after unauthorized access"
  The title and body join the CI compromise and the HCP Terraform access, while Aikido (https://www.aikido.dev/blog/hcp-terraform-unauthorized-access) says 'HashiCorp reports both incidents in the same security bulletin but hasn't said whether they're connected' and the Dec 7 Aikido post says it 'has not said ... whether this access is connected to the CI activity'. The entry carries the 'not said how the attacker got in' half of that sentence but not the 'not said whether connected' half; add it so the pairing is not read as one intrusion.

#13 · runs/2026-12-10/2026-12-10T0355Z-intel · "seven additions in the window, five covered by new entries, CVE-2026-144435 and CVE-2026-23871 dropped as borderline"
  bridge_uses cisa-kev: kev_window_diff shows 7 additions, 5 COVERED (CVE-2026-145693 on the existing 2026-12-07 Exchange entry, via an internal record; CVE-2026-131530, -142748, -145717, -52910 on new entries), CVE-2026-144435 MENTION-ONLY and CVE-2026-23871 NOT COVERED. 'Five covered by new entries' should read four new entries plus one KEV-tag record on an existing entry (the narrative paragraph already says it correctly).

### F14 Quantifier without source

#1 · 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now · claim 945347913c · "fixed in 7.3.8.3 and used against three SSO servers in October 2026, no CVE"
  CrowdStrike (https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/) counts 'three successive compromises of Apereo Central Authentication Service (CAS)', i.e. three environments, not three servers: Case 2 'gained RCE at two neighboring hosts (HOST1 and HOST2)' and Case 3 'compromise of three load-balanced Apereo CAS servers'. The title also states the theme-header flaw as the thing used, while the page says 'The likely initial vector was an unauthenticated ... SpEL injection' and 'strongly suggests' the match (the body and sourcing_note hedge it, the title drops it). Say 'three SSO deployments' and keep 'likely'.
  class: count

#2 · 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now · claim b87610a876 · "Apereo CAS RCE used against three SSO servers, about 9,000 TOTP seeds taken; no CVE, update to 7.3.9 or 8.0.5"
  Same count slip: CrowdStrike's number is three compromises (three victim environments); the servers involved are two hosts at the insurer and 'three load-balanced Apereo CAS servers' at the US insurer, so 'three SSO servers' names a population the source does not count. Use 'three SSO compromises' or 'three SSO deployments'.
  class: count

#3 · 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now · claim c200935c93 · "since CrowdStrike saw it used against three SSO servers"
  Count as above (CrowdStrike counts three compromises, not three servers) and 'saw it used' drops the hedge: CrowdStrike 'did not directly observe' the first exploit and calls the match to the September flaw the 'likely initial vector'. Reword to 'since CrowdStrike links three SSO compromises to it as the likely entry point'.
  class: count

#6 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 78ff20bfe9 · "commits from machine accounts whose author email does not match the organization's, which StepSecurity found on every attacker commit"
  StepSecurity (https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline) says 'Every attacker commit from the Vault bot used the author email ...'. The entry widens it to every attacker commit of both bot accounts. Restore 'from the Vault bot'.
  class: scope

### F18 Action-item discipline

#5 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 3ddbf22a4a · "Pin Terraform, provider and Vault versions with dependency lock files to releases published before 2026-12-05, fetch them only from official channels, and pause automated upgrades of HashiCorp software until HashiCorp lifts that guidance."
  HCSEC-2026-64 says 'Pin Terraform dependencies using Terraform dependency lock files', use official channels and temporarily avoid automated upgrades. It says nothing about Vault versions (lock files are a Terraform provider mechanism, so the instruction is not executable for Vault) or a 'releases published before 2026-12-05' cutoff, which is the composer's own addition and conflicts with HashiCorp's finding that releases verified so far are authentic. Reduce to the bulletin's three steps.
  class: actions

### Verdict

NEEDS_FIXES (truth: 7, editorial: 1, advisory: 5)

Coverage: no missed angle found (Holcim, Emperador's early-November Swiss victim, sits outside the window and the Nestlé entry's source set; Fivetran, DoorDash have no entries but are not relevant to the constituency)
Claims: 71 in scope, 71 with a verdict row (F14 4, F18 1, F3 4, F4 1, ok 61)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now
  claim_id: 945347913c
  url_or_quote: "fixed in 7.3.8.3 and used against three SSO servers in October 2026, no CVE"
  summary: "CrowdStrike (https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/) counts 'three successive compromises of Apereo Central Authentication Service (CAS)', i.e. three environments, not three servers: Case 2 'gained RCE at two neighboring hosts (HOST1 and HOST2)' and Case 3 'compromise of three load-balanced Apereo CAS servers'. The title also states the theme-header flaw as the thing used, while the page says 'The likely initial vector was an unauthenticated ... SpEL injection' and 'strongly suggests' the match (the body and sourcing_note hedge it, the title drops it). Say 'three SSO deployments' and keep 'likely'."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now
  claim_id: b87610a876
  url_or_quote: "Apereo CAS RCE used against three SSO servers, about 9,000 TOTP seeds taken; no CVE, update to 7.3.9 or 8.0.5"
  summary: "Same count slip: CrowdStrike's number is three compromises (three victim environments); the servers involved are two hosts at the insurer and 'three load-balanced Apereo CAS servers' at the US insurer, so 'three SSO servers' names a population the source does not count. Use 'three SSO compromises' or 'three SSO deployments'."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now
  claim_id: c200935c93
  url_or_quote: "since CrowdStrike saw it used against three SSO servers"
  summary: "Count as above (CrowdStrike counts three compromises, not three servers) and 'saw it used' drops the hedge: CrowdStrike 'did not directly observe' the first exploit and calls the match to the September flaw the 'likely initial vector'. Reword to 'since CrowdStrike links three SSO compromises to it as the likely entry point'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now
  claim_id: 4d1a5a7d7b
  url_or_quote: "CrowdStrike reports three compromises of Apereo CAS single sign-on servers in October 2026 through an unauthenticated remote code execution flaw that Apereo fixed in 7.3.8.3 on 2026-09-08 and that has no CVE"
  summary: "CrowdStrike: 'While the initial exploit vector was not directly observed' and 'The likely initial vector was an unauthenticated Spring Expression Language (SpEL) injection vulnerability in Apereo CAS with no assigned CVE'; the tie to Apereo's 2026-09-08 flaw is 'closely match' / 'strongly suggests'. The immediate_action (the field readers act on) states the Apereo-fixed flaw as the established vector; the body and sourcing_note keep it as likely. Carry 'likely' into the sentence."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: 3ddbf22a4a
  url_or_quote: "Pin Terraform, provider and Vault versions with dependency lock files to releases published before 2026-12-05, fetch them only from official channels, and pause automated upgrades of HashiCorp software until HashiCorp lifts that guidance."
  summary: "HCSEC-2026-64 says 'Pin Terraform dependencies using Terraform dependency lock files', use official channels and temporarily avoid automated upgrades. It says nothing about Vault versions (lock files are a Terraform provider mechanism, so the instruction is not executable for Vault) or a 'releases published before 2026-12-05' cutoff, which is the composer's own addition and conflicts with HashiCorp's finding that releases verified so far are authentic. Reduce to the bulletin's three steps."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: 78ff20bfe9
  url_or_quote: "commits from machine accounts whose author email does not match the organization's, which StepSecurity found on every attacker commit"
  summary: "StepSecurity (https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline) says 'Every attacker commit from the Vault bot used the author email ...'. The entry widens it to every attacker commit of both bot accounts. Restore 'from the Vault bot'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  claim_id: fbb66f233a
  url_or_quote: "so an organization whose staff hold guest accounts in Nestlé's tenant has its people in the leaked samples"
  summary: "BleepingComputer says only that the samples 'include both internal Nestlé employee accounts and external guest accounts'. It does not say every guest account is in the samples (a 218.4 KB sample and a 62 MB archive against a claimed 987,400 records), and the entry's own takeaway tells the reader to ask the Nestlé contact 'whether those accounts were in the affected directory'. Say the guest accounts of such an organization may be among the records the groups claim."
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  url_or_quote: "entities/registry.yaml actor:emperador summary: 'Data-extortion group that listed Nestlé on 2026-12-06 with an $80 million demand and, per BleepingComputer, an earlier victim Holcim in early November'"
  summary: "The cited BleepingComputer page has no mention of Holcim (0 hits in both cached bodies). The Holcim claim (Emperador attacked Holcim in early November, per Inside IT) is on the watson.ch article the run read (https://www.watson.ch/wirtschaft/schweiz/806686628-80-millionen-dollar-gefordert-nestle-untersucht-moeglichen-cyberangriff). Re-attribute the clause to watson.ch/Inside IT or drop it from the registry summary."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily
  claim_id: 6768437c46
  url_or_quote: "Infomaniak: backups of a few hundred customer accounts downloaded; encryption key reached, data treated as exposed"
  summary: "(low confidence) Infomaniak's status page says the download covered 'une partie des copies de sauvegarde' and that 'quelques centaines de comptes clients' were concerned; Fuites Infos reports the e-mail says the copies were 'potentiellement' downloaded. The headline reads as every backup of those accounts downloaded. 'a download of backups concerning a few hundred customer accounts' keeps the source's scope."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now
  claim_id: 35e2802755
  url_or_quote: "CrowdStrike recommends updating to release 7.3.8.3 or later, egress allowlists for CAS instances, monitoring for anomalous child processes of the Java CAS process, and minimal containers with interpreters such as JShell and Python restricted where not required"
  summary: "(low confidence) The CrowdStrike recommendation list reads 'Consider deploying CAS instances in minimal containers with only the runtime dependencies required for operation, and disable or restrict interpreters such as JShell and Python where not operationally required'. The hedge 'Consider' is dropped for that one item."
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador
  claim_id: eefaa110e6
  url_or_quote: "techniques: [T1087.004]"
  summary: "(low confidence) T1087.004 is Cloud Account Discovery. BleepingComputer and Dow Jones state no attacker behavior: only that the groups claim Entra ID directory records and that BleepingComputer found matching user records. How the directory was obtained (enumeration, common third party, independent breach) is explicitly unknown ('it is unclear whether ... obtained the data from a common third party'). The id is an inference from the data type, not a described behavior."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  url_or_quote: "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended after unauthorized access"
  summary: "The title and body join the CI compromise and the HCP Terraform access, while Aikido (https://www.aikido.dev/blog/hcp-terraform-unauthorized-access) says 'HashiCorp reports both incidents in the same security bulletin but hasn't said whether they're connected' and the Dec 7 Aikido post says it 'has not said ... whether this access is connected to the CI activity'. The entry carries the 'not said how the attacker got in' half of that sentence but not the 'not said whether connected' half; add it so the pairing is not read as one intrusion."
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-10/2026-12-10T0355Z-intel
  url_or_quote: "seven additions in the window, five covered by new entries, CVE-2026-144435 and CVE-2026-23871 dropped as borderline"
  summary: "bridge_uses cisa-kev: kev_window_diff shows 7 additions, 5 COVERED (CVE-2026-145693 on the existing 2026-12-07 Exchange entry, via an internal record; CVE-2026-131530, -142748, -145717, -52910 on new entries), CVE-2026-144435 MENTION-ONLY and CVE-2026-23871 NOT COVERED. 'Five covered by new entries' should read four new entries plus one KEV-tag record on an existing entry (the narrative paragraph already says it correctly)."
```

## Retro

The ledger passages for several Apereo/CrowdStrike claims pointed at the truncated extract; the raw html body had to be grepped with a custom alternation to confirm cases 2 and 3, which cost two extra reads.
A scope row for a registry-derived claim (entities key text) does not exist, so a misattributed registry summary (Holcim) is only reachable by a lookup; a ledger row per registry summary of a new entity key would catch it.
none otherwise
