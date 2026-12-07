**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-07T04:31:20Z · ended_at=2026-12-07T04:36:06Z · duration_seconds=286

## Verification report: 2026-12-07T0356Z-intel (iter2.s2, role post-fix)

### Deltas

- 3 (ExtendThemes title, Kubio-only execution): confirmed fixed, title names Kubio as the plugin that ran the script; Wordfence: 'Kubio was the only plugin for which we observed the malicious notice execute'.
- 4 (ExtendThemes summary, feeds per plugin group): confirmed fixed, one feed per group (kubiobuilder.com for Kubio, extendthemes.com for the four legacy plugins), no execution observed through the other seven.
- 5 (ExtendThemes opening clause): confirmed fixed, 'its JavaScript can run' keeps the hedge; para 2 states SiteLeads and iConvert feeds were clean. One residual: para 2 drops 'observed' and 'in our tests' (F3, low confidence).
- 6 (Gambit EC2 credentials to ECR hop): confirmed fixed, sentence now carries Secrets Manager, long-term key, wildcard role, then ECR; matches the page.
- 7 (Gambit record 'four' to 'three' US victims): confirmed fixed, record summary says three (bus company, retailer, print-on-demand platform), matching the section.
- 8 (Ling/ARTEX tie to retail operator): partly fixed. tool:artex is gone from entities and the section says Gambit does not tie the actor to the retail operator. But the fix added an unsupported clause (see F13).
- 9 (ARTEX name collision): not cleanly fixed. The disambiguating clause asserts 'an actor's earlier name and not the open-source penetration-testing framework', which Gambit's page does not state (F13).
- 10 (ExtendThemes detection tells): confirmed fixed, 404 on /wp-admin/x and the notification transient are now in Detection with the Wordfence citation.
- 11 (ExtendThemes priority): confirmed, high is calibrated: active compromise, no display delay, more than 80,000 installations, feed still serving payload at last check (11:16 UTC 2026-12-06), plugins closed, action inside seven days.

### F3 Citation does not support the claim

#4 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 859c7ebf6c · "(low confidence) In the attack examined only Kubio executed the notice; the matching notice on the older plugins' feed was cached but failed their date check"
  (low confidence) Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) writes 'Kubio was the only plugin for which we observed the malicious notice execute. The matching notice on the legacy feed was cached but failed the plugins’ date check in our tests.' The clause drops 'observed' and 'in our tests', turning an observation limit into a flat statement (the summary keeps it: 'no execution was observed'). Restore 'observed' and 'in Wordfence's tests'.
  class: modality

### F7 Drop

#5 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · "(low confidence) Control-plane behavior in these cases: the bus company's agent read EC2 node-role credentials ... At a US retailer ... At a US print-on-demand platform"
  (low confidence) The new section sits on the Strix/Cairn/Hermes retail-campaign entry and, after saying Gambit does not tie the Ling actor to that operator, presents the parking operator, bus company, retailer and print-on-demand cases without saying whether Gambit ties them to it either. The synthesis page (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) introduces the retail campaign only as 'one of our previous investigations' and never states that these four victims belong to it. A reader of this entry will take them as the campaign's victims, and the entry's techniques gained T1525, T1552.005 and T1078.004 from them. Add one clause saying the post does not say whether these victims belong to that campaign (or confine the update to what the page does tie to it, e.g. its Cairn attack-graph and 'nearly 150 companies targeted in that week' passages).

### F11 Editorial / less-is-more flags

#6 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · "**Triage:** every request comes from the administrator's own browser and IP address, so server logs resemble normal administration"
  The Triage line carries no discriminator, only the caveat that server logs look normal; the discriminators Wordfence gives (404 on /wp-admin/x, the cache-rebuild.php request, the notification transient) are already in Detection. Either name the discriminator here or drop the label; the techniques list also leaves unmapped the masquerade Wordfence describes ('poses as "WP Object Cache Extension" version 1.1.3 by "CachePress Team"', mu-plugin names from 'a pool of 19 legitimate-sounding names'), T1036.

#7 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · "(low confidence) registry incident:extendthemes-poisoned-notification-feeds-2026-12 description: 'two vendor-operated feeds that eight ExtendThemes WordPress plugins poll'"
  (low confidence) The registry description of the entry's incident key (shown by coverage_lookup.py) says eight plugins poll the two poisoned feeds, the framing the entry itself corrected. Wordfence says the four older plugins poll extendthemes.com, Kubio polls kubiobuilder.com, and SiteLeads and iConvert request their own product sites' feeds, which were clean. Align the registry text with the entry.

### F13 Analytical link as fact

#1 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim e4d745860e · "a rebranded ARTEX, an actor's earlier name and not the open-source penetration-testing framework of that name"
  The disambiguation asserts what Gambit's ARTEX is. Gambit (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) says only 'The same threat actor, or more precisely “Ling” - its rebranded ARTEX, employed very different techniques depending on the target.' and, in another passage, 'ARTEX test markers appeared in push notifications received by users of a mobile application', which reads like a tool's artifacts. Nowhere does it call ARTEX an actor's earlier name or say it is not the framework; the store's own coverage uses 'rebranded' for the framework (Microsoft entry: 'a modified version of ARTEX, rebranded Hounded'). Replace the clause with what the page carries, for example: Gambit calls it Ling, its rebranded ARTEX, and does not say whether that ARTEX is the open-source penetration-testing framework other coverage tracks under that name.
  class: attribution

### F14 Quantifier without source

#2 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim 2e172c9ab8 · "(low confidence) It describes most of today's autonomous attacks as noisy"
  (low confidence) Gambit's summary bullet says 'While many of today’s autonomous attacks are noisy and relatively easy to spot' and its FAQ says 'Many of today's autonomous AI attacks are relatively noisy'; the body says 'out-of-the-box agentic attacks are generally noisy'. 'most' is a stronger quantifier than the two 'many' statements about today's autonomous attacks. Use 'many' (or Gambit's 'generally noisy' for out-of-the-box agentic attacks).
  class: scope

#3 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim b687e6fa7e · "(low confidence) that most such attacks are noisy"
  (low confidence) The record summary repeats the 'most' quantifier; Gambit says 'many of today’s autonomous attacks are noisy'. Change together with the section sentence.
  class: count

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 6)

Coverage: not assessed here (checks 19 and 20 belong to shard s1); dedup lookup shows no earlier ExtendThemes/Kubio entry, the new entry is the only store entry citing the Wordfence post
Claims: 32 in scope, 32 with a verdict row (F13 1, F14 2, F3 1, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: e4d745860e
  url_or_quote: "a rebranded ARTEX, an actor's earlier name and not the open-source penetration-testing framework of that name"
  summary: "The disambiguation asserts what Gambit's ARTEX is. Gambit (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) says only 'The same threat actor, or more precisely “Ling” - its rebranded ARTEX, employed very different techniques depending on the target.' and, in another passage, 'ARTEX test markers appeared in push notifications received by users of a mobile application', which reads like a tool's artifacts. Nowhere does it call ARTEX an actor's earlier name or say it is not the framework; the store's own coverage uses 'rebranded' for the framework (Microsoft entry: 'a modified version of ARTEX, rebranded Hounded'). Replace the clause with what the page carries, for example: Gambit calls it Ling, its rebranded ARTEX, and does not say whether that ARTEX is the open-source penetration-testing framework other coverage tracks under that name."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: 2e172c9ab8
  url_or_quote: "(low confidence) It describes most of today's autonomous attacks as noisy"
  summary: "(low confidence) Gambit's summary bullet says 'While many of today’s autonomous attacks are noisy and relatively easy to spot' and its FAQ says 'Many of today's autonomous AI attacks are relatively noisy'; the body says 'out-of-the-box agentic attacks are generally noisy'. 'most' is a stronger quantifier than the two 'many' statements about today's autonomous attacks. Use 'many' (or Gambit's 'generally noisy' for out-of-the-box agentic attacks)."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: b687e6fa7e
  url_or_quote: "(low confidence) that most such attacks are noisy"
  summary: "(low confidence) The record summary repeats the 'most' quantifier; Gambit says 'many of today’s autonomous attacks are noisy'. Change together with the section sentence."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 859c7ebf6c
  url_or_quote: "(low confidence) In the attack examined only Kubio executed the notice; the matching notice on the older plugins' feed was cached but failed their date check"
  summary: "(low confidence) Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) writes 'Kubio was the only plugin for which we observed the malicious notice execute. The matching notice on the legacy feed was cached but failed the plugins’ date check in our tests.' The clause drops 'observed' and 'in our tests', turning an observation limit into a flat statement (the summary keeps it: 'no execution was observed'). Restore 'observed' and 'in Wordfence's tests'."
- code: F7
  category: drop
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  url_or_quote: "(low confidence) Control-plane behavior in these cases: the bus company's agent read EC2 node-role credentials ... At a US retailer ... At a US print-on-demand platform"
  summary: "(low confidence) The new section sits on the Strix/Cairn/Hermes retail-campaign entry and, after saying Gambit does not tie the Ling actor to that operator, presents the parking operator, bus company, retailer and print-on-demand cases without saying whether Gambit ties them to it either. The synthesis page (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) introduces the retail campaign only as 'one of our previous investigations' and never states that these four victims belong to it. A reader of this entry will take them as the campaign's victims, and the entry's techniques gained T1525, T1552.005 and T1078.004 from them. Add one clause saying the post does not say whether these victims belong to that campaign (or confine the update to what the page does tie to it, e.g. its Cairn attack-graph and 'nearly 150 companies targeted in that week' passages)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  url_or_quote: "**Triage:** every request comes from the administrator's own browser and IP address, so server logs resemble normal administration"
  summary: "The Triage line carries no discriminator, only the caveat that server logs look normal; the discriminators Wordfence gives (404 on /wp-admin/x, the cache-rebuild.php request, the notification transient) are already in Detection. Either name the discriminator here or drop the label; the techniques list also leaves unmapped the masquerade Wordfence describes ('poses as \"WP Object Cache Extension\" version 1.1.3 by \"CachePress Team\"', mu-plugin names from 'a pool of 19 legitimate-sounding names'), T1036."
- code: F11
  category: editorial-advisory
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  url_or_quote: "(low confidence) registry incident:extendthemes-poisoned-notification-feeds-2026-12 description: 'two vendor-operated feeds that eight ExtendThemes WordPress plugins poll'"
  summary: "(low confidence) The registry description of the entry's incident key (shown by coverage_lookup.py) says eight plugins poll the two poisoned feeds, the framing the entry itself corrected. Wordfence says the four older plugins poll extendthemes.com, Kubio polls kubiobuilder.com, and SiteLeads and iConvert request their own product sites' feeds, which were clean. Align the registry text with the entry."
```

## Retro

The scope's Gambit passages for the Ling/ARTEX claim point at the Railway sentence but not at the second ARTEX use (test-marker caption); a grep of the page for the entity name across all uses would have surfaced it in the passage block.
none for tooling; one page read per source sufficed.
