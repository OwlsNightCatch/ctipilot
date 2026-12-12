**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:02:35Z · ended_at=2026-12-12T05:07:22Z · duration_seconds=287

## Verification report: 2026-12-12T0356Z-intel (iter2.s2, role post-fix)

### Deltas

- 3 (hashicorp Aikido clause): confirmed fixed, 'no count' clause now rests on HashiCorp's bulletin and the Aikido clause is dated 'as of its 2026-12-10 update' (page: Last updated December 10, 2026)
- 6 (bedag, communique relayed by Inside IT): confirmed fixed, text reads 'Bedag's communique, as Inside IT relays it' and the page carries 'Das Bundesamt fuer Cybersicherheit sei ueber den Angriff informiert worden'
- 7 (bedag, watson scope statement): confirmed fixed, now attributed to Keystone-SDA's report and the takeaway says 'the reported scope'
- 13 (bedag, Kantonspolizei statement): confirmed fixed, Exposure carries the police statement with the watson.ch cite and the 'on current findings' hedge
- 16 (jira, probing sourcing): confirmed fixed, Canadian Cyber Centre update of 2026-12-07 now cited for the exploitation-attempts clause and the wider 'prior to' range
- 17 (jira, vulnerable component): component now named in Exposure, Detection and body, but the new body clause 'The CCB ties the flaw to ...' is cited only to Daily Security Review (new F3 on claim 1d84030d25)
- 18 (jira, event_date): confirmed acceptable, 2026-12-07 matches the Canadian Cyber Centre page 'Update: December 7, 2026'
- 20 (jira, action): confirmed fixed, actions[0] is the upgrade only and the log check stays in Detection
- 36 (secret blizzard, causal clause): confirmed fixed, no hash/filename-evasion causal clause remains
- 43 (secret blizzard, T1082): confirmed fixed, T1082 present in techniques and the body describes host reconnaissance (page: 'Host reconnaissance: Collects and serializes information about the compromised system')

### F3 Citation does not support the claim

#1 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · claim 1d84030d25 · "The CCB ties the flaw to a request filter that Jira's bundled Issue Collector plugin registers for legacy jQuery resource URLs under the download path, and Daily Security Review says a double URL-decode in that filter lets traversal sequences escape the web root ([Daily Security Review, 2026-12-08](https://dailysecurityreview.com/resources/jira-data-center-flaws-cve-2026-21606-cve-2026-21607-attacked/))"
  The single citation ending this sentence is the Daily Security Review page, which says only 'The flaw sits in the bundled Issue Collector plugin. A filter swaps old jQuery URLs, but a double URL-decode lets traversal sequences escape the web root.' The first clause, attributed to the CCB (a request filter 'registered by Jira's bundled Issue Collector plugin for legacy jQuery resource URLs under the download path'), is on the CCB page, not on the cited one. Fix: cite the CCB advisory after the CCB clause and keep the Daily Security Review citation for the double-decode clause.

#2 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim c22a77a0e5 · "sends messages over HTTPS POST with a fresh AES key per message wrapped in RSA and an XOR layer on top"
  Microsoft says both layers are configurable ('Both layers are configurable and designed to support multiple implementations') and describes RSA_AES (type 48) and the XOR scheme (type 20785) only for 'the samples we analyzed'. The entry states the RSA-wrapped AES key and XOR layer as ShadowWraith's behaviour generally and drops the bound. Fix: say 'in the samples Microsoft analyzed' (or equivalent) before the RSA_AES and XOR description.
  class: modality

### F4 Unsupported / hallucinated facts

#3 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim f024d3df4f · "**Detection:** Process lineage and window telemetry: several hidden GUI processes from one .NET assembly that enumerate each other's windows by title"
  No cited page says the FrostyStash processes come from one assembly. Microsoft lists separate SHA-256 hashes per component ('2af7b5... (bridge component), dfd5cb... (network component), and e1d16f...') and Google describes distinct STOCKSTAY components (STOCKBROKER, STOCKMARKET) as separate samples, so the discriminator is unsupported and would mislead a hunt keyed on one binary. Fix: drop 'from one .NET assembly' (hidden GUI processes that find each other by window title and pass COPYDATASTRUCT messages).

### F11 Editorial / less-is-more flags

#5 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · "**Exposure:** organizations on HCP Terraform: the service stays suspended, HashiCorp says a small subset of customers was impacted and notified them directly"
  Service status that can change is written undated ('the service stays suspended'); the bulletin's 2026-12-11 18:25 UTC update says 'HCP Terraform services continue to be suspended'. Write 'as of 2026-12-11' so a reader after restoration is not misled.

### F14 Quantifier without source

#4 · 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith · claim c198e2767a · "Microsoft Threat Intelligence is the only publisher of the ShadowWraith, Storm-2453 and FrostyMorph analysis"
  Google's earlier report (https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering, 2026-06-25) carries a section 'K1MORPHER String Obfuscation' ('Analysis of K1MORPHER shows the ability to perform runtime deobfuscation of a range of datatypes'), and Microsoft itself says 'Similar to Google's findings, we observed that FrostyStash and Kazuar are protected by an obfuscation library component we refer to as FrostyMorph (also known as K1MORPHER)'. 'Only publisher' of the FrostyMorph analysis is therefore wrong. Fix: limit the exclusivity to ShadowWraith and Storm-2453 and say Google earlier described the same obfuscator as K1MORPHER.
  class: scope

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 1)

Coverage: no missed angle found in this shard; whole-run checks 19 and 20 belong to shard s1
Claims: 58 in scope, 58 with a verdict row (F14 1, F3 2, F4 1, ok 54)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  claim_id: 1d84030d25
  url_or_quote: "The CCB ties the flaw to a request filter that Jira's bundled Issue Collector plugin registers for legacy jQuery resource URLs under the download path, and Daily Security Review says a double URL-decode in that filter lets traversal sequences escape the web root ([Daily Security Review, 2026-12-08](https://dailysecurityreview.com/resources/jira-data-center-flaws-cve-2026-21606-cve-2026-21607-attacked/))"
  summary: "The single citation ending this sentence is the Daily Security Review page, which says only 'The flaw sits in the bundled Issue Collector plugin. A filter swaps old jQuery URLs, but a double URL-decode lets traversal sequences escape the web root.' The first clause, attributed to the CCB (a request filter 'registered by Jira's bundled Issue Collector plugin for legacy jQuery resource URLs under the download path'), is on the CCB page, not on the cited one. Fix: cite the CCB advisory after the CCB clause and keep the Daily Security Review citation for the double-decode clause."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
  claim_id: c22a77a0e5
  url_or_quote: "sends messages over HTTPS POST with a fresh AES key per message wrapped in RSA and an XOR layer on top"
  summary: "Microsoft says both layers are configurable ('Both layers are configurable and designed to support multiple implementations') and describes RSA_AES (type 48) and the XOR scheme (type 20785) only for 'the samples we analyzed'. The entry states the RSA-wrapped AES key and XOR layer as ShadowWraith's behaviour generally and drops the bound. Fix: say 'in the samples Microsoft analyzed' (or equivalent) before the RSA_AES and XOR description."
- code: F4
  category: hallucinated-fact
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
  claim_id: f024d3df4f
  url_or_quote: "**Detection:** Process lineage and window telemetry: several hidden GUI processes from one .NET assembly that enumerate each other's windows by title"
  summary: "No cited page says the FrostyStash processes come from one assembly. Microsoft lists separate SHA-256 hashes per component ('2af7b5... (bridge component), dfd5cb... (network component), and e1d16f...') and Google describes distinct STOCKSTAY components (STOCKBROKER, STOCKMARKET) as separate samples, so the discriminator is unsupported and would mislead a hunt keyed on one binary. Fix: drop 'from one .NET assembly' (hidden GUI processes that find each other by window title and pass COPYDATASTRUCT messages)."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/secret-blizzard-microsoft-reverse-engineers-shadowwraith
  claim_id: c198e2767a
  url_or_quote: "Microsoft Threat Intelligence is the only publisher of the ShadowWraith, Storm-2453 and FrostyMorph analysis"
  summary: "Google's earlier report (https://cloud.google.com/blog/topics/threat-intelligence/stockstay-turla-intelligence-gathering, 2026-06-25) carries a section 'K1MORPHER String Obfuscation' ('Analysis of K1MORPHER shows the ability to perform runtime deobfuscation of a range of datatypes'), and Microsoft itself says 'Similar to Google's findings, we observed that FrostyStash and Kazuar are protected by an obfuscation library component we refer to as FrostyMorph (also known as K1MORPHER)'. 'Only publisher' of the FrostyMorph analysis is therefore wrong. Fix: limit the exclusivity to ShadowWraith and Storm-2453 and say Google earlier described the same obfuscator as K1MORPHER."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  url_or_quote: "**Exposure:** organizations on HCP Terraform: the service stays suspended, HashiCorp says a small subset of customers was impacted and notified them directly"
  summary: "Service status that can change is written undated ('the service stays suspended'); the bulletin's 2026-12-11 18:25 UTC update says 'HCP Terraform services continue to be suspended'. Write 'as of 2026-12-11' so a reader after restoration is not misled."
```

## Retro

The scope file needed two ranged Reads (about 70 KB); the passages were pointers only and every verdict still needed the page grep.
A per-page grep with a broad alternation (one call per page) covered all claims; none.
